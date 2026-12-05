## Main design decisions and trade-offs

1. **Hidden dependencies** (`date.today()`, the global `stripe` module and the global `session`). This is quick to write but hard to test, because you have to monkeypatch module globals. Passing in `today` and a `charge` function adds two parameters and makes the tests simple.

2. **Committing after each user.** The upside is that one user's failure doesn't undo the others. The downside is that the charge and the database write aren't atomic. If the commit fails or the process dies after Stripe succeeds, the user stays on `trial` and **gets charged again the next night**. To fix this, pass a Stripe idempotency key built from the user and their trial period.

3. **Catching only `CardError`.** Declined cards become `past_due`, which is correct. But `APIConnectionError`, `RateLimitError` or a missing `stripe_id` will crash the run and skip every user after that one. The alternative is to catch `StripeError` for each user, log it, and leave them on `trial` so they're retried. The trade-off is failing loudly versus finishing the batch. I'd isolate each user and add alerting.

4. **`date.today()` uses the server's local time.** If `trial_ends` is meant to be UTC, you can be off by one day at the boundary. That's another reason to pass `today` in.

5. **`.all()` and the hardcoded price.** Both are fine at your current size. Later you can process users in batches and make the price a parameter.

## How to test it

CI should never reach real Stripe. Use three layers:

- **Most tests:** a real test database that rolls back after each test, with `app.db.session` pointed at it, plus a fake charge function.
- **Optional request-format check:** run Stripe's official `stripe-mock` container in CI and point `stripe.api_base` at it. This checks that your requests are well-formed without touching the internet.
- **Staging only:** Stripe test-mode keys with test cards. For example, `4000000000000341` attaches to the customer but declines when charged.

First, make a small change so the date and the charge function can be passed in:

```python
def charge_expired_trials(today=None, charge=None):
    today = today or datetime.date.today()
    charge = charge or stripe.PaymentIntent.create
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        try:
            charge(amount=2900, currency="usd", customer=u.stripe_id,
                   off_session=True, confirm=True,
                   idempotency_key=f"trial-end-{u.id}-{u.trial_ends}")
            u.plan = "pro"
        except stripe.error.CardError:
            u.plan = "past_due"
        session.commit()
```

Tests (pytest; `db` and `make_user` are your own fixtures):

```python
import datetime, pytest, stripe
from unittest.mock import Mock

TODAY = datetime.date(2026, 12, 5)
DAY = datetime.timedelta(days=1)

@pytest.fixture(autouse=True)
def no_real_stripe(monkeypatch):
    def boom(*a, **k): raise AssertionError("real Stripe call in tests")
    monkeypatch.setattr(stripe.PaymentIntent, "create", boom)
    monkeypatch.setattr(stripe, "api_key", None)

def test_charges_only_expired_trials(db, make_user):
    due   = make_user(plan="trial", trial_ends=TODAY)
    late  = make_user(plan="trial", trial_ends=TODAY - 3 * DAY)
    early = make_user(plan="trial", trial_ends=TODAY + DAY)
    paid  = make_user(plan="pro",   trial_ends=TODAY - 30 * DAY)
    charge = Mock()
    charge_expired_trials(today=TODAY, charge=charge)
    charged = {c.kwargs["customer"] for c in charge.call_args_list}
    assert charged == {due.stripe_id, late.stripe_id}
    assert (due.plan, early.plan, paid.plan) == ("pro", "trial", "pro")

def test_decline_marks_past_due(db, make_user):
    u = make_user(plan="trial", trial_ends=TODAY)
    err = stripe.error.CardError("declined", None, "card_declined")
    charge_expired_trials(today=TODAY, charge=Mock(side_effect=err))
    assert u.plan == "past_due"

def test_outage_does_not_skip_later_users(db, make_user):
    a = make_user(plan="trial", trial_ends=TODAY)
    b = make_user(plan="trial", trial_ends=TODAY)
    charge = Mock(side_effect=[stripe.error.APIConnectionError("down"), None])
    charge_expired_trials(today=TODAY, charge=charge)
    assert (a.plan, b.plan) == ("trial", "pro")  # fails today: you need to decide this behavior

def test_rerun_charges_nobody(db, make_user):
    make_user(plan="trial", trial_ends=TODAY)
    charge_expired_trials(today=TODAY, charge=Mock())
    second = Mock()
    charge_expired_trials(today=TODAY, charge=second)
    second.assert_not_called()
```

The `autouse` fixture is your safety net: if any test forgets to pass in a fake, it fails right away instead of reaching Stripe. Setting `api_key = None` adds a second guard.

Also add tests that the idempotency key stays the same across runs, and that a failed `commit()` after a successful charge doesn't lead to a second charge. That second case is the one most likely to cost you money.