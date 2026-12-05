Keep Stripe out of CI entirely. Put it behind a small wrapper class you own (an adapter). The fast tests use a fake of that wrapper and a real test database. A separate job checks the wrapper against Stripe's test mode.

**1. Pass the outside dependencies in.** Feathers (*Working Effectively with Legacy Code*) defines legacy code as code without tests, and says you usually have to change it a little before you can test it. This function has three hidden inputs: Stripe, the clock and the global `session`. Pass them in as arguments, without changing what the code does:

```python
# billing/gateway.py: the only module that imports stripe
class StripeGateway:
    def charge(self, customer_id):
        try:
            stripe.PaymentIntent.create(amount=2900, currency="usd", customer=customer_id,
                                        off_session=True, confirm=True)
            return "paid"
        except stripe.error.CardError:
            return "declined"

# billing/trials.py
def charge_expired_trials(session, gateway, today):
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        u.plan = "pro" if gateway.charge(u.stripe_id) == "paid" else "past_due"
        session.commit()

# cron entry point
def main():
    charge_expired_trials(session, StripeGateway(), datetime.date.today())
```

Why not just `mock.patch("stripe.PaymentIntent.create")`? *Growing Object-Oriented Software* says to mock only types you own. A patched SDK behaves the way you guessed it does, and you have to recheck that guess on every SDK upgrade. Faking your own one-method interface is easy:

```python
class FakeGateway:
    def __init__(self, declines=(), errors=()):
        self.declines, self.errors, self.charged = set(declines), set(errors), []
    def charge(self, customer_id):
        if customer_id in self.errors:
            raise ConnectionError
        self.charged.append(customer_id)
        return "declined" if customer_id in self.declines else "paid"
```

**2. Unit tests: real database, fake Stripe.** Don't mock `session`, because the query filter is the logic you most need to test. Use a throwaway SQLite or Postgres database. *The Pragmatic Programmer* says to test states, not lines: due today (the `<=` boundary), overdue, due tomorrow, already pro, declined, and a second run.

```python
def test_nightly_run(db):
    today = date(2026, 12, 5)
    db.add_all([User(stripe_id="due", plan="trial", trial_ends=today),
                User(stripe_id="late", plan="trial", trial_ends=today - timedelta(3)),
                User(stripe_id="tomorrow", plan="trial", trial_ends=today + timedelta(1)),
                User(stripe_id="pro", plan="pro", trial_ends=today)])
    gw = FakeGateway(declines={"late"})
    charge_expired_trials(db, gw, today)
    assert {u.stripe_id: u.plan for u in db.query(User)} == \
        {"due": "pro", "late": "past_due", "tomorrow": "trial", "pro": "pro"}
    charge_expired_trials(db, gw, today)       # second run charges nobody
    assert sorted(gw.charged) == ["due", "late"]
```

Then break the code on purpose once: change `<=` to `<` and confirm the test fails.

**3. Pin down the risky behaviour before fixing it.** Use `FakeGateway(errors=...)` to write tests that record what the code does now. Then fix each problem as a separate, deliberate change:

- **Other Stripe errors stop the run.** A timeout or rate limit isn't a `CardError`, so it escapes the loop. Everyone after that user waits until tomorrow.
- **Customers can be charged twice.** If Stripe takes the money but the call times out or the commit fails, the user stays on `trial` and gets charged again the next night. Adding an `idempotency_key` isn't enough, because Stripe may delete keys after 24 hours. Also save a `charging` state before the call, and reconcile those rows afterwards.
- **The date depends on the server.** `date.today()` uses the server's timezone, so check which day "today" should mean.

**4. Test the wrapper against Stripe test mode, outside normal CI.** Mark these tests `@pytest.mark.stripe` and give them an `sk_test_` key. Run them nightly, and whenever `gateway.py` or the Stripe SDK version changes. Test mode can't move real money. Two tests are enough:

- a customer with `pm_card_visa` should return `"paid"`;
- a customer with `pm_card_chargeCustomerFail` should return `"declined"`.

These catch Stripe or SDK changes that your fake can't. *Clean Code* calls them "learning tests" and suggests rerunning them on each new release.

If retry or dunning rules grow, move the decision logic into a pure function that the database and Stripe code call. Then you can test it with plain values (Seemann's "impure/pure/impure sandwich"). Right now it's one line, so that isn't worth doing yet.