**The short answer:** don't mock Stripe directly. Put it behind a small wrapper you own, test the job against a fake wrapper and a real test database, and test the wrapper against Stripe's test mode in a separate suite that doesn't run on every PR.

**Three problems to fix while you're in there**

1. **No idempotency key.** Suppose the charge succeeds but `commit()` fails, or two runs overlap. The user stays on `trial` and gets charged again next time.
2. **Only `CardError` is caught.** A network error, a rate limit or a missing `stripe_id` ends the loop, so everyone after that user goes uncharged tonight.
3. **Hidden dependencies.** The job reads `date.today()` and the global `stripe` module itself, so a test can't control either one.

**Step 0: pin the current behaviour.** Before you restructure, write two or three throwaway tests that record what the code does today. Use pytest's `monkeypatch` on `stripe.PaymentIntent.create` and freeze the date. Include the case where a non-card error stops the loop. Then refactor with those tests running.

**The new shape**

```python
# billing.py: the only module that imports stripe
@dataclass
class ChargeResult:
    ok: bool
    reason: str | None = None

class StripeBilling:
    def charge(self, customer_id: str, cents: int, key: str) -> ChargeResult:
        try:
            stripe.PaymentIntent.create(amount=cents, currency="usd", customer=customer_id,
                                        off_session=True, confirm=True, idempotency_key=key)
            return ChargeResult(ok=True)
        except stripe.error.CardError as e:
            return ChargeResult(ok=False, reason=e.code)

# jobs.py
def charge_expired_trials(session, billing, today):
    users = session.query(User).filter(User.trial_ends <= today, User.plan == "trial").all()
    for u in users:
        try:
            result = billing.charge(u.stripe_id, 2900, key=f"trial-conversion-{u.id}")
        except Exception:
            log.exception("charge failed for user %s; retrying next run", u.id)
            session.rollback()
            continue
        u.plan = "pro" if result.ok else "past_due"
        session.commit()

if __name__ == "__main__":
    charge_expired_trials(session, StripeBilling(), datetime.date.today())
```

**Unit tests (every CI run, no network)**

Use a fake that records calls, not a mock that checks call order. Run against a real test database (SQLite or a Postgres container) and assert on the users' plans afterwards.

```python
class FakeBilling:
    def __init__(self, declines=(), errors=()):
        self.declines, self.errors, self.charges = set(declines), set(errors), []
    def charge(self, customer_id, cents, key):
        if customer_id in self.errors:
            raise ConnectionError("boom")
        self.charges.append((customer_id, cents, key))
        return ChargeResult(ok=customer_id not in self.declines, reason="card_declined")

def test_charges_only_expired_trials(db):
    db.add_all([User(id=1, stripe_id="cus_a", plan="trial", trial_ends=date(2026, 12, 5)),
                User(id=2, stripe_id="cus_b", plan="trial", trial_ends=date(2026, 12, 6)),
                User(id=3, stripe_id="cus_c", plan="pro",   trial_ends=date(2026, 12, 1))])
    billing = FakeBilling()
    charge_expired_trials(db, billing, today=date(2026, 12, 5))
    assert billing.charges == [("cus_a", 2900, "trial-conversion-1")]
    assert db.get(User, 1).plan == "pro"
```

Also cover:
- a declined card ends up as `past_due`;
- an error on one user doesn't stop the others, and that user stays on `trial`;
- running the job twice charges nobody twice;
- the idempotency key is the same for a given user on every run.

After writing each test, break the code once (drop the key, catch the error outside the loop) and check the test fails.

**Stripe contract tests (kept apart)**

Mark these `@pytest.mark.stripe`. They run only on a nightly schedule or when `billing.py` changes, and they skip unless `STRIPE_API_KEY` starts with `sk_test_`. Also fail loudly if a key starting with `sk_live_` ever shows up in CI. Test mode moves no real money, so the real danger is a live key in CI, not test-mode calls.

Use test customers with `pm_card_visa` and `pm_card_chargeCustomerFail` attached, then check:
- the first customer's charge returns `ok=True`;
- the second returns `ok=False` with a decline code;
- calling `charge` twice with the same key creates only one PaymentIntent.

That last check confirms the double-charge protection really works.

**One caveat:** Stripe only remembers idempotency keys for about 24 hours, which is roughly one nightly cycle. If a network error hides a charge that actually went through, tomorrow's retry could charge again. If that matters, save the PaymentIntent ID on the user, or look it up by metadata before charging.

*Sources: Feathers, Working Effectively with Legacy Code (pin behaviour before changing untested code; keep network tests apart); Freeman & Pryce, Growing Object-Oriented Software (only mock types you own); The Pragmatic Programmer (break the code to check the test fails).*