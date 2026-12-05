## Design decisions and trade-offs

1. **The clock is read inside the function** (`date.today()`). This keeps the code simple, but tests then depend on the real date and the server's timezone. Passing `today` in as a parameter costs almost nothing and makes tests repeatable.

2. **`stripe` and `session` are used as globals.** That means less setup code, but testing needs `mock.patch` on module paths, which breaks easily. Passing in a small `charge` function makes each test a plain function call.

3. **Each user is charged, then committed, with no idempotency key.** Committing per user limits the damage if something fails mid-run. But Stripe and your DB aren't one transaction. If the commit fails or the process dies after a successful charge, the user stays `trial` and **gets charged again tomorrow**. There are two fixes:
   - An idempotency key is cheap, but Stripe can drop keys after 24 hours, so it won't protect the next night's run.
   - Writing a `charging` state before the call is safer, but you then need a way to sort out users stuck in that state.

4. **Only `CardError` is caught.** A network error, a rate limit, or a user with no `stripe_id` crashes the loop, and everyone after that user is skipped. Failing fast makes problems visible. Isolating each user and alerting keeps the batch going. For billing, I'd isolate and alert.

5. **`.all()` and the hardcoded amount** are fine at this scale. Revisit them when you have more users or prices change.

## Testing

Your normal CI doesn't need to reach Stripe at all. Use three layers.

**1. Unit tests on every CI run, with a fake charge function and a real test database.** This needs a small refactor:

```python
def charge_expired_trials(today=None, charge=None):
    today = today or datetime.date.today()
    charge = charge or _stripe_charge
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        try:
            charge(u.stripe_id, idempotency_key=f"trial-convert-{u.id}")
            u.plan = "pro"
        except stripe.error.CardError:
            u.plan = "past_due"
        except stripe.error.StripeError:
            log.exception("charge failed for user %s", u.id)
            continue
        session.commit()

def _stripe_charge(customer_id, idempotency_key):
    stripe.PaymentIntent.create(amount=2900, currency="usd", customer=customer_id,
                                off_session=True, confirm=True,
                                idempotency_key=idempotency_key)
```

```python
class FakeCharge:
    def __init__(self, decline=(), error=()):
        self.calls, self.decline, self.error = [], set(decline), set(error)
    def __call__(self, customer_id, idempotency_key):
        self.calls.append(customer_id)
        if customer_id in self.decline:
            raise stripe.error.CardError("declined", None, "card_declined")
        if customer_id in self.error:
            raise stripe.error.APIConnectionError("timeout")

def test_only_expired_trials_charged(db):
    make_user("cus_due", trial_ends=D, plan="trial")
    make_user("cus_later", trial_ends=D + timedelta(days=1), plan="trial")
    make_user("cus_pro", trial_ends=D - timedelta(days=30), plan="pro")
    fake = FakeCharge()
    charge_expired_trials(today=D, charge=fake)
    assert fake.calls == ["cus_due"]
```

Cases to cover:
- `trial_ends == today` is charged; tomorrow is not.
- A successful charge sets `pro`; a decline sets `past_due`.
- A network error on user A still lets user B get charged.
- A null `stripe_id` is handled.
- **The commit fails after a successful charge.** Patch `session.commit` to raise, run the job twice, and check what happens. This test shows the double-charge gap.

Use the same database engine as production (for example, Postgres in a container), not mocks. The query is half the logic, and SQLite can behave differently with date comparisons.

**2. Contract test against stripe-mock**, Stripe's official mock server, which runs in Docker. Point `stripe.api_base` at it to check that your call's parameters match the real API. This needs no network access and no keys. It won't simulate declines realistically, so it only checks that the request is well-formed.

**3. Test-mode smoke test**, run nightly or before deploys rather than on every PR. Test-mode `sk_test_` keys **can't move real money**, so hitting Stripe this way is safe, just slower and occasionally flaky. Useful test payment methods:
- `pm_card_visa`: the charge succeeds.
- Card `4000000000000341`: attaches to the customer, then is declined when charged.
- Card `4000002760003184`: requires authentication, so with `off_session=True` the user should end up `past_due`.

Add a guard so a live key can never sneak in:

```python
assert stripe.api_key.startswith("sk_test_"), "refusing to run with live key"
```

**Before you trust it in production,** add a `--dry-run` flag that logs who would be charged and how much. Run it against production data for a few nights before you switch it on. Also set up an alert if the job raises or charges an unusual number of users. The tests check the logic, but the dry run and alert are what will catch a bad query before you double-charge 3,000 people.