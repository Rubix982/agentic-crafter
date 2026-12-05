**Short version:** your CI should never call Stripe. Replace Stripe with a mock at the point where your code calls it, run the query against a real test database, and pass the date in as an argument. Save real Stripe calls for a separate job that uses test-mode keys.

## 1. Two small code changes

```python
def charge_expired_trials(today=None):
    today = today or datetime.date.today()
    ...
        stripe.PaymentIntent.create(
            amount=2900, currency="usd", customer=u.stripe_id,
            off_session=True, confirm=True,
            idempotency_key=f"trial-{u.id}-{u.trial_ends}",
        )
```

Passing `today` in means you don't need a time-freezing library. The idempotency key is the more important fix. Right now, if the job crashes after the Stripe call but before `commit()`, or cron runs it twice, a customer gets charged twice. With the key, Stripe treats the retry as the same charge.

## 2. Make real calls impossible in CI

```python
# conftest.py
@pytest.fixture(autouse=True)
def no_real_stripe(monkeypatch):
    monkeypatch.setattr(stripe, "api_key", "sk_test_invalid")
```

Also add `pytest-socket` and run with `--disable-socket`, so a forgotten mock fails the test instead of making a network call. Never store a `sk_live_` key in CI secrets.

## 3. Unit tests

Point `app.db.session` at a real database (in-memory SQLite or a throwaway Postgres) and roll back after each test. The filter is half the logic, so don't mock it. `make_user` below is a small fixture you'd write to insert users.

```python
from datetime import date, timedelta
from unittest.mock import patch
import pytest, stripe
from app.billing import charge_expired_trials

TODAY = date(2026, 12, 5)

@pytest.fixture
def create():
    with patch("app.billing.stripe.PaymentIntent.create") as m:
        yield m

def test_charges_only_expired_trials(make_user, create):
    today   = make_user(trial_ends=TODAY, plan="trial", stripe_id="cus_1")
    overdue = make_user(trial_ends=TODAY - timedelta(3), plan="trial", stripe_id="cus_2")
    future  = make_user(trial_ends=TODAY + timedelta(1), plan="trial", stripe_id="cus_3")
    paying  = make_user(trial_ends=TODAY - timedelta(1), plan="pro", stripe_id="cus_4")

    charge_expired_trials(today=TODAY)

    calls = create.call_args_list
    assert {c.kwargs["customer"] for c in calls} == {"cus_1", "cus_2"}
    assert all(c.kwargs["amount"] == 2900 and c.kwargs["idempotency_key"] for c in calls)
    assert [u.plan for u in (today, overdue, future, paying)] == ["pro", "pro", "trial", "pro"]

def test_decline_marks_past_due_and_continues(make_user, create):
    bad = make_user(trial_ends=TODAY, plan="trial", stripe_id="cus_bad")
    ok  = make_user(trial_ends=TODAY, plan="trial", stripe_id="cus_ok")

    def fake(**kw):
        if kw["customer"] == "cus_bad":
            raise stripe.error.CardError("declined", None, "card_declined")
    create.side_effect = fake

    charge_expired_trials(today=TODAY)
    assert (bad.plan, ok.plan) == ("past_due", "pro")
```

## 4. Tests that will find real bugs

- **Errors other than card declines:** `APIConnectionError`, `RateLimitError`, or `InvalidRequestError` (for example, a customer with no payment method or a `None` `stripe_id`) aren't caught. One of them stops the whole loop, and every user after that one goes uncharged that night. Write a test with `side_effect=stripe.error.APIConnectionError("boom")`. Then decide what should happen (probably: log it, leave the user on `trial`, retry tomorrow) and fix the code.
- **Time zones:** `date.today()` uses the server's local time zone. Decide whether a trial ends at midnight UTC or some other time, and test that boundary.
- **3D Secure on off-session charges:** some cards require the customer to approve the payment, which they can't do at night. Stripe reports this as a `CardError` with code `authentication_required`. Right now those users become `past_due`. Make sure that's what you want, since you might prefer to email them instead.

## 5. Checking against real Stripe, outside the PR checks

Mocks only prove your code works with *your idea* of how Stripe behaves. To check the real behavior:

- **`stripe-mock`**, Stripe's official local fake server, checks that your parameter names and request shapes are valid. It runs in CI with no network and no real key.
- **A nightly or manual job in Stripe test mode**, using test customers with payment methods like `pm_card_visa` (succeeds), `pm_card_chargeCustomerFail` (attaches but every charge is declined), and `pm_card_authenticationRequired`. This catches Stripe API changes without any real money involved.

Make the mocked tests the required check on every PR. The other two are extra checks that shouldn't block merges.