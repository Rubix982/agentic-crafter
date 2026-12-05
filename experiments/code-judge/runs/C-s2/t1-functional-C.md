I changed this in three steps. Nothing tests this function yet, and the refactor changes what callers can see.

**1. Pin the current behaviour first.** Write one test with a small fixture: a gold customer and a regular one, a cancelled order, an order whose customer doesn't exist, two orders for the same customer, and one order from another month. Assert the dict the function returns today. Also search the code for `['total']`. The current function writes `o['total']` into the caller's orders, and a template or another function may read it.

**2. Refactor into a pure core and move the side effects out:**

```python
from collections import defaultdict
from typing import NamedTuple

GOLD_RATE = 0.9

class MonthSummary(NamedTuple):
    customers: dict      # customer_id -> {'name', 'orders', 'revenue'}
    order_totals: dict   # order_id -> total
    skipped: list        # order ids

def order_total(order, customer):
    rate = GOLD_RATE if customer['tier'] == 'gold' else 1
    return sum(line['unit_price'] * line['qty'] * rate for line in order['lines'])

def summarise_month(orders, customers, month):
    by_id = {c['id']: c for c in customers}
    in_month = [o for o in orders if o['date'].month == month]

    def billable(o):
        return o['status'] != 'cancelled' and o['customer_id'] in by_id

    billed = [o for o in in_month if billable(o)]
    totals = {o['id']: order_total(o, by_id[o['customer_id']]) for o in billed}

    per_customer = defaultdict(list)
    for o in billed:
        per_customer[o['customer_id']].append(totals[o['id']])

    return MonthSummary(
        customers={cid: {'name': by_id[cid]['name'],
                         'orders': len(ts),
                         'revenue': sum(ts)}
                   for cid, ts in per_customer.items()},
        order_totals=totals,
        skipped=[o['id'] for o in in_month if not billable(o)],
    )
```

The logging moves to the Flask view:

```python
summary = summarise_month(orders, customers, month)
app.logger.info("skipped %d orders", len(summary.skipped))
```

What changed and why:
- **Inputs are no longer changed.** Each order's total comes back in `order_totals` instead of being written into the caller's dicts. If step 1 found code reading `o['total']`, point it at `order_totals`.
- **The print moved to the caller.** The core now only turns data into data, so tests don't have to capture stdout. Callers also get the skipped order ids, not just a count.
- **Customer lookup is a dict**, so the work grows with the number of orders, not orders × customers. One small difference: if customer ids can repeat, the old loop used the first match and this uses the last.
- **The totals are worked out the same way.** The discount is still applied per line and revenue is added in the same order, so the float results match the step-1 test exactly.
- **One loop stays.** The `defaultdict` loop only fills a local variable that no caller can see. I kept it rather than using recursion or `reduce` because Python doesn't optimise tail calls and the loop is easier to read.

**3. Then fix two real bugs, each in its own commit, updating the pinned test on purpose:**
- **The year is ignored.** `o['date'].month == month` puts January 2025 and January 2026 together as soon as you have more than a year of orders. Pass a `year` as well and compare both; the change is one line in `in_month`.
- **Money is stored as floats.** Multiplying floats by `0.9` produces totals like `89.99999999`. Use `Decimal` prices (or integer cents) with `GOLD_RATE = Decimal("0.9")`, and round once per invoice. The `else 1` rate already works with `Decimal`.

Keeping these fixes out of the refactor means a failing test in step 2 always means you broke something, never that you fixed something.

Sources: Feathers, *Working Effectively with Legacy Code* (characterization tests, p. 186); Seemann, "Impureim sandwich" (side effects at the edges).