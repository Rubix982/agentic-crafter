Keep Stripe out of CI entirely. Put a thin wrapper around Stripe, swap in a fake for it in tests, and run the query against a real test database. A few separate tests then check the wrapper against Stripe's **test mode**, which never moves real money.

### 1. Pin today's behaviour before changing anything

You can get a first test without editing the code. Patch `stripe.PaymentIntent.create` and fix the date (freezegun works). Then assert what happens now: who gets charged, which plans change, and what happens on `CardError`. Patching a library you don't own isn't a good long-term approach, but it holds the current behaviour in place while you refactor.

### 2. Pass in the dependencies (behaviour unchanged)

```python
# billing/stripe_gateway.py — the only module that imports stripe
import stripe

class CardDeclined(Exception):
    pass

def charge(customer_id, amount_cents):
    try:
        stripe.PaymentIntent.create(amount=amount_cents, currency="usd",
            customer=customer_id, off_session=True, confirm=True)
    except stripe.error.CardError as e:
        raise CardDeclined(str(e)) from e

# billing/trials.py
def charge_expired_trials(session, charge, today):
    users = session.query(User).filter(User.trial_ends <= today,
                                       User.plan == "trial").all()
    for u in users:
        try:
            charge(u.stripe_id, 2900)
            u.plan = "pro"
        except CardDeclined:
            u.plan = "past_due"
        session.commit()

# nightly job
charge_expired_trials(session, stripe_gateway.charge, datetime.date.today())
```

### 3. Fast tests: fake payments, real database

Use a real test database, ideally the same engine as production in a container. The filter is the logic most likely to be wrong, and a mocked `session.query` wouldn't test it at all.

```python
TODAY = date(2026, 12, 6)

class FakeGateway:
    def __init__(self, declines=()):
        self.declines, self.calls = set(declines), []
    def charge(self, customer_id, amount):
        self.calls.append((customer_id, amount))
        if customer_id in self.declines:
            raise CardDeclined()

def test_charges_only_expired_trials(db):
    add_user(db, "cus_due",    trial_ends=TODAY,                     plan="trial")
    add_user(db, "cus_future", trial_ends=TODAY + timedelta(days=1), plan="trial")
    add_user(db, "cus_pro",    trial_ends=TODAY - timedelta(days=9), plan="pro")
    gw = FakeGateway()
    charge_expired_trials(db, gw.charge, TODAY)
    assert gw.calls == [("cus_due", 2900)]
    assert plan_of(db, "cus_due") == "pro"

def test_declined_card_marks_past_due(db):
    add_user(db, "cus_bad", trial_ends=TODAY, plan="trial")
    charge_expired_trials(db, FakeGateway(declines={"cus_bad"}).charge, TODAY)
    assert plan_of(db, "cus_bad") == "past_due"
```

Check that these tests can actually fail: change `<=` to `<` and make sure the first test breaks.

### 4. A few tests against Stripe's test mode, kept apart from CI

Add 3–4 tests for `stripe_gateway.charge` that use Stripe's test payment methods: `pm_card_visa`, `pm_card_chargeDeclined` and `pm_card_authenticationRequired`. Mark them `@pytest.mark.stripe` and run them nightly or before upgrading the Stripe SDK. Skip them unless a key is set, and refuse to run with anything that isn't a test key:

```python
key = os.environ.get("STRIPE_TEST_KEY", "")
if not key.startswith("sk_test_"):
    pytest.skip("Stripe test-mode key required")
```

These tests also show you what Stripe really raises in each case, and they catch it when a new SDK version changes that.

### Problems the tests will expose (fix each as a separate change)

1. **Customers can be charged twice.** If the commit fails, or the job dies after Stripe accepts the charge, the user stays on `"trial"`. The next night charges them again. Fix it in two parts:
   - Pass `idempotency_key=f"trial-conversion-{u.id}"`. That covers retries on the same night, since Stripe keeps keys for about 24 hours.
   - Before calling Stripe, set and commit a `"charging"` plan. After a crash, that user then needs a person to look at them instead of being charged again automatically.

   Test it with a fake that records the charge and then raises.
2. **One bad customer stops the whole run.** Errors other than a declined card currently escape the loop: network errors, rate limits, a missing `stripe_id` (`InvalidRequestError`). When that happens, nobody after that user gets charged tonight. Catch `stripe.error.StripeError` for each user, log it, and leave the user in trial to retry. Test it by making the fake raise for the second of three users and checking the third is still charged.
3. **`date.today()` uses the server's local timezone.** Passing `today` in means the job can use `datetime.now(timezone.utc).date()`, if UTC is what "trial ended" means for you.

Write the tests from steps 1 and 3 first, then make these fixes, so each change shows up as a deliberate edit to a test.

Sources: Feathers, *Working Effectively with Legacy Code* (testing untested code first, seams); Freeman & Pryce, *Growing Object-Oriented Software* ("only mock types you own"); *Clean Code* ch. 8 (tests that check a third-party API); *The Pragmatic Programmer* (break code on purpose to test your tests).