**Short version:** add two seams to the job, the clock and billing. Test the job against a fake billing object and a real test database. Keep the few real-Stripe tests out of the normal CI run.

**1. Add the seams without changing behaviour.** Put Stripe behind a small adapter that you own, and let the job take the date and the billing object as arguments. The defaults mean the cron call doesn't change.

```python
# billing.py: the only module that imports stripe
class StripeBilling:
    def charge_trial_conversion(self, user) -> bool:
        """True if charged, False if the card was declined."""
        try:
            stripe.PaymentIntent.create(amount=2900, currency="usd", customer=user.stripe_id,
                                        off_session=True, confirm=True)
            return True
        except stripe.error.CardError:
            return False

def charge_expired_trials(today=None, billing=None, db=session):
    today = today or datetime.date.today()
    billing = billing or StripeBilling()
    users = db.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        u.plan = "pro" if billing.charge_trial_conversion(u) else "past_due"
        db.commit()
```

It behaves exactly as before, including letting non-card errors through.

**2. Job tests: fake billing, real database.** Don't mock `stripe` or the query. The filter holds most of the logic, so run it against a test database (in-memory SQLite or a throwaway Postgres).

```python
class FakeBilling:
    def __init__(self, declined=()):
        self.declined, self.charged = set(declined), []
    def charge_trial_conversion(self, user):
        self.charged.append(user.id)
        return user.id not in self.declined

TODAY = date(2026, 12, 6)

def test_charges_only_due_trials(db):
    due = make_user(db, plan="trial", trial_ends=TODAY)  # boundary of <=
    early = make_user(db, plan="trial", trial_ends=TODAY + timedelta(days=1))
    paid = make_user(db, plan="pro", trial_ends=TODAY - timedelta(days=30))
    billing = FakeBilling()
    charge_expired_trials(today=TODAY, billing=billing, db=db)
    assert billing.charged == [due.id]
    assert (due.plan, early.plan, paid.plan) == ("pro", "trial", "pro")

def test_declined_card_marks_past_due(db):
    u = make_user(db, plan="trial", trial_ends=TODAY)
    charge_expired_trials(today=TODAY, billing=FakeBilling(declined={u.id}), db=db)
    assert u.plan == "past_due"
```

These tests record what the code does today. Write them before fixing anything in step 4. Then make sure each one can fail: change `<=` to `<` and check that the first test breaks.

**3. Test Stripe itself with a few adapter tests, outside normal CI.**
- Mark them `@pytest.mark.stripe` and run PRs with `-m "not stripe"`.
- Run them nightly, or when `billing.py` changes.
- Use a `sk_test_` key. Add a fixture that fails if the key has any other prefix, so a live key can never be used.
- Use Stripe's test payment methods: `pm_card_visa` should return `True`. `pm_card_chargeCustomerFail` should return `False`, because it attaches to a customer fine and then declines the charge.

Test mode moves no money. The real cost is flaky network calls, which is why these run separately.

These tests also show what Stripe actually does. For example, I'm not sure a PaymentIntent uses the customer's default payment method when you don't pass `payment_method=`. If it doesn't, every charge raises `InvalidRequestError`, not `CardError`, and these tests will show it.

**4. Bugs to fix, each as a separate change once the tests are in place:**
- **Double charges.** The charge happens before the commit. If the commit fails or the process dies between the two, the user is still `trial` and gets charged again the next night.
  - Pass `idempotency_key=f"trial-conversion-{user.id}"`. Stripe only keeps keys for about 24 hours, so this covers retries on the same day.
  - For crashes, also commit a `"charging"` state before calling Stripe, and alert on rows that stay in that state.
- **One bad user stops the run.** Any non-card error (network failure, rate limit, missing `stripe_id`) ends the loop and skips everyone after that user. Catch `stripe.error.StripeError` for each user, log it and carry on. Test this with a fake that raises.
- **Time zone.** `date.today()` gives the server's local date. If `trial_ends` is stored in UTC, pass in `today` from a UTC clock.

Sources: Feathers, *Working Effectively with Legacy Code* (seams, tests that record current behaviour); Freeman & Pryce, *Growing Object-Oriented Software* ("only mock types that you own"); Martin, *Clean Code* ch. 8 (tests at third-party boundaries).