You don't need to call Stripe at all in CI. Make two small changes so the job is easy to test, then test your own logic against a fake payment gateway and a real test database.

## 1. Make the hidden inputs into parameters

Right now the date and the Stripe client are fixed inside the function. Pass them in instead. While you're there, fix two real bugs that tests would catch:

- **Double charging:** if the job crashes or reruns, the same customer can be charged twice. Fix: add an idempotency key, so Stripe treats a retried request as the same charge.
- **One error stops the whole run:** any Stripe error other than a card decline (a network timeout, or a user with no `stripe_id`) crashes the loop, and everyone after that user is skipped.

```python
PRICE_CENTS = 2900

def charge_expired_trials(session, today=None, gateway=stripe.PaymentIntent):
    today = today or datetime.date.today()
    users = (session.query(User)
             .filter(User.trial_ends <= today, User.plan == "trial")
             .all())
    for u in users:
        try:
            gateway.create(
                amount=PRICE_CENTS, currency="usd", customer=u.stripe_id,
                off_session=True, confirm=True,
                idempotency_key=f"trial-convert-{u.id}",
            )
            u.plan = "pro"
        except stripe.error.CardError:
            u.plan = "past_due"
        except stripe.error.StripeError:
            log.exception("charge failed for user %s", u.id)
            continue  # leave on trial; retry next run
        session.commit()
```

## 2. Unit tests: fake gateway, real database

Don't mock the database query. The filter is exactly the logic you want to check, so run it against a real test database (rolled back after each test). Fake only Stripe.

```python
import datetime as dt
from unittest.mock import Mock
import pytest, stripe

TODAY = dt.date(2026, 12, 5)

@pytest.fixture
def gateway():
    return Mock()

def make_user(session, ends, plan="trial", stripe_id="cus_1"):
    u = User(trial_ends=ends, plan=plan, stripe_id=stripe_id)
    session.add(u); session.commit()
    return u

def test_charges_expired_trial(session, gateway):
    u = make_user(session, TODAY - dt.timedelta(days=1))
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    kw = gateway.create.call_args.kwargs
    assert (kw["amount"], kw["customer"], kw["off_session"]) == (2900, "cus_1", True)
    assert u.plan == "pro"

def test_trial_ending_today_is_charged(session, gateway):  # boundary: is this intended?
    make_user(session, TODAY)
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    gateway.create.assert_called_once()

@pytest.mark.parametrize("ends,plan", [
    (TODAY + dt.timedelta(days=1), "trial"),  # trial not over yet
    (TODAY - dt.timedelta(days=1), "pro"),    # already converted
])
def test_skips_ineligible(session, gateway, ends, plan):
    make_user(session, ends, plan)
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    gateway.create.assert_not_called()

def test_decline_marks_past_due_and_continues(session, gateway):
    a = make_user(session, TODAY, stripe_id="cus_a")
    b = make_user(session, TODAY, stripe_id="cus_b")
    def fake_create(**kw):
        if kw["customer"] == "cus_a":
            raise stripe.error.CardError("declined", None, "card_declined")
    gateway.create.side_effect = fake_create
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    assert (a.plan, b.plan) == ("past_due", "pro")

def test_network_error_leaves_user_on_trial(session, gateway):
    u = make_user(session, TODAY)
    gateway.create.side_effect = stripe.error.APIConnectionError("timeout")
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    assert u.plan == "trial"

def test_second_run_does_not_recharge(session, gateway):
    make_user(session, TODAY)
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    charge_expired_trials(session, today=TODAY, gateway=gateway)
    gateway.create.assert_called_once()
```

## 3. Make it impossible to hit Stripe from CI

- Don't put any Stripe key in the CI environment.
- Add `pytest-socket` and run with `--disable-socket`. Any accidental network call then fails loudly instead of quietly charging someone.

## 4. Optional: check the requests against Stripe's real API

Mocks only confirm what you *think* Stripe accepts. To check the actual request shape, choose one:

- **stripe-mock:** Stripe's official mock server, run as a Docker container. Point `stripe.api_base` at it. It checks your parameters against the real API definition.
- **A test-mode job:** run nightly or on demand, not on every PR. Use `sk_test_` keys and Stripe's test cards (e.g. `4000000000000341`: it can be saved to a customer, but charges fail). Add a guard so it can't run with a live key:
  ```python
  assert stripe.api_key.startswith("sk_test_"), "refusing to run with live key"
  ```

## One gap tests won't fully close

Suppose the charge succeeds but `session.commit()` fails. The user stays on `"trial"` and gets charged again on a later run. The idempotency key only protects you for about 24 hours, because that's how long Stripe keeps keys. The stronger fix is to save a "charging" state, or the PaymentIntent ID, *before* calling Stripe, and check it on the next run.