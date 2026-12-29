"""style.effects-at-the-edges, toward a functional core: read what the decision needs, decide in a pure function, then write.
The decision can then be tested with plain values, no clock or mail server."""
from datetime import date

# before: reading the clock, deciding and sending are woven together
def send_reminders_before(invoices, mailer, today_fn):
    for inv in invoices:
        if not inv["paid"] and (today_fn() - inv["due"]).days >= 7:
            mailer.append(f"reminder to {inv['email']}")

# after: a pure decision in the middle, effects at the two ends
def reminders_due(invoices, today):
    return [inv["email"] for inv in invoices if not inv["paid"] and (today - inv["due"]).days >= 7]

def send_reminders_after(invoices, mailer, today_fn):
    for email in reminders_due(invoices, today_fn()):  # read once, decide, then write
        mailer.append(f"reminder to {email}")

if __name__ == "__main__":
    invs = [{"email": "a@x", "paid": False, "due": date(2026, 12, 1)},
            {"email": "b@x", "paid": True, "due": date(2026, 12, 1)},
            {"email": "c@x", "paid": False, "due": date(2026, 12, 27)}]
    m1, m2, today = [], [], lambda: date(2026, 12, 29)
    send_reminders_before(invs, m1, today); send_reminders_after(invs, m2, today)
    assert m1 == m2 == ["reminder to a@x"]
    assert reminders_due(invs, date(2026, 12, 29)) == ["a@x"]   # the decision, tested with plain values
    print("ok: same mail; the rule is now a pure function")
