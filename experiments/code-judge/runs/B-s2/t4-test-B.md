Don't mock Stripe in CI at all. Move the clock, the database session and the Stripe call out of the function and pass them in. Then CI can test the logic against a fake you own, and Stripe gets a few separate tests in test mode.

**1. Put Stripe behind a thin wrapper you own**

GOOS says "Only mock types that you own." If you mock `stripe.PaymentIntent.create` directly, your tests depend on how the Stripe library is called, and you have to recheck them on every library upgrade.

```python
# billing.py: the only file that imports stripe
class StripeBilling:
    def charge_trial_conversion(self, user) -> bool:
        try:
            stripe.PaymentIntent.create(amount=2900, currency="usd", customer=user.stripe_id,
                                        off_session=True, confirm=True)
            return True
        except stripe.error.CardError:
            return False

# job.py
def charge_expired_trials(session, charge, today):
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        u.plan = "pro" if charge(u) else "past_due"
        session.commit()

def main():
    charge_expired_trials(session, StripeBilling().charge_trial_conversion, datetime.date.today())
```

**2. Test the job with a fake billing class and a real test database**

The `<=` boundary is in the query, which is your own code, so don't mock the query chain. Use the same database engine as production, because SQLite handles dates differently.

```python
class FakeBilling:
    def __init__(self, declines=()):
        self.declines, self.charged = set(declines), []
    def charge(self, user):
        self.charged.append(user.stripe_id)
        return user.stripe_id not in self.declines

def test_charges_expired_trials(db_session):
    db_session.add_all([
        User(stripe_id="ok",    plan="trial", trial_ends=date(2026, 12, 5)),
        User(stripe_id="bad",   plan="trial", trial_ends=date(2026, 12, 4)),
        User(stripe_id="later", plan="trial", trial_ends=date(2026, 12, 6)),
        User(stripe_id="paid",  plan="pro",   trial_ends=date(2026, 1, 1)),
    ])
    billing = FakeBilling(declines={"bad"})
    charge_expired_trials(db_session, billing.charge, today=date(2026, 12, 5))

    assert sorted(billing.charged) == ["bad", "ok"]
    assert {u.stripe_id: u.plan for u in db_session.query(User)} == {
        "ok": "pro", "bad": "past_due", "later": "trial", "paid": "pro"}
```

The test data covers the risky cases, not just every line: a trial ending today, one that ended yesterday, one ending tomorrow, and a customer already on pro. Then check the test itself (The Pragmatic Programmer): change `<=` to `<` once and make sure the test fails.

I check the final plans and who was charged rather than the exact calls made. That's Fowler's "classical" style, and those tests survive refactoring. A mockist would assert the exact calls, which ties the tests to the implementation.

**3. Test the wrapper against Stripe test mode, separately**

- Write a few tests using an `sk_test_` key and Stripe's test payment methods (`pm_card_visa`, `pm_card_chargeDeclined`). Test mode can't move real money.
- Skip these tests unless the key is set, and add `assert key.startswith("sk_test_")` as a guard.
- Run them nightly or when `billing.py` or the Stripe library version changes, not on every PR.
- Clean Code calls these "learning tests": after each library upgrade they show whether Stripe's behaviour changed.

**What the tests will show you**

Feathers' approach is to record what the code does now, then change behaviour as separate commits, each with its own test:

- **Other Stripe errors stop the run.** Errors like `APIConnectionError` or `RateLimitError` stop the loop, so everyone after that user is skipped until the next night.
- **A customer can be charged twice.** If the charge succeeds but the commit fails, or the job dies in between, the user is still on "trial" and gets charged again the next night. Fix this with `idempotency_key=f"trial-conversion-{u.id}"`.
- **The date depends on the server.** `date.today()` uses the server's local timezone.
- **Customers who need to re-authenticate become past_due.** An off-session charge that needs card authentication (SCA) fails with `CardError`, so those users are marked `past_due`. That may be what you want, but decide it on purpose.

If you'd rather not change any code before a test exists, start with one temporary test that monkeypatches `stripe.PaymentIntent.create`. Delete it once the wrapper is in place.