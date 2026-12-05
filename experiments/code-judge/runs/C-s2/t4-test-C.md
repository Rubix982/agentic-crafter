The main fix is to keep Stripe out of your CI unit tests entirely. Pass Stripe, the date and the database session into the job instead of reaching for them inside it. Then test the job with a fake payment gateway against a real test database, and test a thin Stripe wrapper on its own in Stripe's test mode.

**Two bugs the tests should catch first**

1. **Customers can be charged twice.** If the process dies after `PaymentIntent.create` succeeds but before `commit`, the user is still `"trial"`, so the rerun charges them again. Send an idempotency key for each user. Stripe keeps keys for about 24 hours, so this protects reruns on the same night.
2. **One bad customer can block everyone after them.** Any error other than `CardError` (a deleted customer, a `None` stripe_id, a timeout) stops the loop. If the error is permanent, the job fails on the same user every night and nobody after them is ever charged.

```python
# billing/gateway.py: the only module that imports stripe
import stripe

class Declined(Exception): ...
class ChargeFailed(Exception): ...

class StripeGateway:
    def charge(self, customer_id, cents, idempotency_key):
        try:
            stripe.PaymentIntent.create(
                amount=cents, currency="usd", customer=customer_id,
                off_session=True, confirm=True, idempotency_key=idempotency_key)
        except stripe.error.CardError as e:
            raise Declined() from e
        except stripe.error.StripeError as e:
            raise ChargeFailed() from e

# billing/trials.py
def charge_expired_trials(session, gateway, today):
    users = session.query(User).filter(
        User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        try:
            gateway.charge(u.stripe_id, 2900, f"trial-end-{u.id}")
            u.plan = "pro"
        except Declined:
            u.plan = "past_due"
        except ChargeFailed:
            log.exception("charge failed, user %s", u.id)  # stays "trial", retried tomorrow
            continue
        session.commit()
```

The nightly entry point connects the real pieces: `charge_expired_trials(session, StripeGateway(), datetime.now(timezone.utc).date())`. Choose the timezone on purpose, because `date.today()` uses the server's local date.

Only fake code you own. A fake of this one `charge` method won't drift from reality. A patched `stripe.PaymentIntent` can stop matching the real SDK when you upgrade it.

**CI unit tests (no network)**

```python
class FakeGateway:
    def __init__(self, declines=(), failures=()):
        self.calls, self.declines, self.failures = [], set(declines), set(failures)
    def charge(self, customer_id, cents, idempotency_key):
        self.calls.append((customer_id, cents, idempotency_key))
        if customer_id in self.failures: raise ChargeFailed()
        if customer_id in self.declines: raise Declined()

def test_charges_due_trials_and_isolates_failures(db):
    make_trial_users(db, e=date(2026,12,1), a=date(2026,12,4), b=date(2026,12,5),
                     c=date(2026,12,6), d=date(2026,12,1))
    gw = FakeGateway(declines={"cus_d"}, failures={"cus_e"})
    charge_expired_trials(db, gw, today=date(2026,12,5))
    assert plans(db) == {"a": "pro", "b": "pro", "c": "trial",
                         "d": "past_due", "e": "trial"}
```

- **Use the same database engine as production** (a throwaway Postgres in CI), not SQLite or a mocked session. Half the logic is in the query filter.
- **Add one test each** for two more cases: users already on `"pro"` are skipped, and the same user always gets the same idempotency key.
- **Check the tests can fail.** Change `<=` to `<` on purpose and confirm a test goes red.

**Testing against Stripe itself**

- Write a few tests of `StripeGateway` in **test mode**: an `sk_test_` key, customers created inside the test, and the test cards `pm_card_visa` and `pm_card_chargeDeclined`. Test mode never moves real money.
- Mark these tests (`@pytest.mark.stripe`) and run them in a separate scheduled job, not on every PR. Also run them when `gateway.py` or the Stripe SDK version changes.
- They also check how Stripe really behaves. For example, it's worth confirming which saved card an off-session PaymentIntent uses when you pass only `customer`.
- Never put a live key in CI.

**Order of work:** first add the new parameters and the wrapper without changing behaviour, and get one test passing. Then fix each bug in its own commit, starting each with a failing test.

Sources: Freeman & Pryce, *Growing Object-Oriented Software* pp. 69–70; Feathers, *Working Effectively with Legacy Code* pp. 14, 186; Hunt & Thomas, *The Pragmatic Programmer* p. 244.