"""style.function-size, toward decomposition: pull a nested block out into a named function, so each reads as one task
at one or two indent levels. (The card's other direction is equally valid: keep a function whole while it reads as one task.)"""
from datetime import date

# before: three levels of nesting, the business rule buried inside
def overdue_report_before(customers, today):
    lines = []
    for c in customers:
        for inv in c["invoices"]:
            if not inv["paid"]:
                if (today - inv["due"]).days > 30:
                    lines.append(f"{c['name']}: {inv['id']}")
    return lines

# after: the rule has a name and a test of its own
def is_long_overdue(invoice, today):
    return not invoice["paid"] and (today - invoice["due"]).days > 30

def overdue_report_after(customers, today):
    return [f"{c['name']}: {inv['id']}" for c in customers for inv in c["invoices"] if is_long_overdue(inv, today)]

if __name__ == "__main__":
    today = date(2026, 12, 29)
    customers = [{"name": "A", "invoices": [{"id": 1, "paid": False, "due": date(2026, 11, 1)},
                                            {"id": 2, "paid": True, "due": date(2026, 10, 1)}]},
                 {"name": "B", "invoices": [{"id": 3, "paid": False, "due": date(2026, 12, 20)}]}]
    assert overdue_report_before(customers, today) == overdue_report_after(customers, today) == ["A: 1"]
    print("ok: same results; the rule is now a named, testable function")
