Two things are wrong beyond readability, and both should be fixed separately from the restructuring:

- **It ignores the year.** It checks only `date.month`, so January 2025 and January 2026 get added together.
- **It changes the caller's data.** It writes `o['total']` into the orders you pass in. Before removing that, search for anything that reads `order['total']` afterwards (templates especially).

You probably don't have tests for this yet. So first write one that records what the function does today: a few orders, one cancelled, one gold customer, one order whose customer is missing. Then restructure, and make the year and `total` changes as their own deliberate commits that update that test.

```python
from collections import defaultdict
from decimal import Decimal
from typing import NamedTuple

GOLD_RATE = Decimal("0.90")

class MonthlySummary(NamedTuple):
    by_customer: dict    # customer_id -> {'name', 'orders', 'revenue'}
    order_totals: dict   # order_id -> Decimal; replaces writing o['total']
    skipped: list        # [(order_id, reason)]

def order_total(order, customer):
    subtotal = sum((l['unit_price'] * l['qty'] for l in order['lines']), Decimal(0))
    return subtotal * GOLD_RATE if customer['tier'] == 'gold' else subtotal

def skip_reason(order, customers_by_id):
    if order['status'] == 'cancelled':
        return 'cancelled'
    if order['customer_id'] not in customers_by_id:
        return 'unknown customer'
    return None

def monthly_summary(orders, customers, year, month):
    customers_by_id = {c['id']: c for c in customers}
    in_month = [o for o in orders
                if (o['date'].year, o['date'].month) == (year, month)]

    skipped = [(o['id'], r) for o in in_month
               if (r := skip_reason(o, customers_by_id))]
    skipped_ids = {oid for oid, _ in skipped}
    billable = [o for o in in_month if o['id'] not in skipped_ids]

    order_totals = {o['id']: order_total(o, customers_by_id[o['customer_id']])
                    for o in billable}

    totals_by_customer = defaultdict(list)
    for o in billable:
        totals_by_customer[o['customer_id']].append(order_totals[o['id']])

    by_customer = {
        cid: {'name': customers_by_id[cid]['name'],
              'orders': len(ts),
              'revenue': sum(ts, Decimal(0))}
        for cid, ts in totals_by_customer.items()
    }
    return MonthlySummary(by_customer, order_totals, skipped)
```

In the Flask route:

```python
summary = monthly_summary(orders, customers, year, month)
if summary.skipped:
    current_app.logger.info("skipped %d orders: %s",
                            len(summary.skipped), summary.skipped)
```

**What changed:**

- **No side effects.** The function now only reads its inputs and returns a result. The `print` moved into the route, so the route does the reading and logging and everything in between can be tested with plain lists. Order totals come back in `order_totals` instead of being written into the caller's orders.
- **Skipped orders keep their reason.** A cancelled order is normal. An order with no matching customer is a data bug, and you'll want to see which one it is.
- **Customers are looked up in a dict.** This replaces the inner search loop, mostly because it reads better. It also means the work grows with orders plus customers rather than orders times customers.
- **Money is `Decimal`, not float.** Multiplying floats by 0.9 can leave totals a cent or so off. This assumes `unit_price` is already a `Decimal` (SQLAlchemy's `Numeric` columns give you that). If your prices are floats, convert them where you load them, not here. Round to cents with `quantize(Decimal("0.01"))` when you produce the invoice.
- **One loop is left, and that's deliberate.** It only fills a local dict that never leaves the function, so callers still see a function with no side effects. In Python that's clearer than sorting and then using `groupby`, or using `reduce`. I avoided recursion because Python has no tail-call optimisation, so a long list would overflow the stack.
- **The signature changed.** It now needs `year` as well as `month`, so every caller has to change too.

**Your decision:** what to do about an order whose customer doesn't exist. Skipping it and reporting it, as now, keeps the monthly run going and puts the problem in the logs. Raising an error stops the run, which is safer because an invoice summary that quietly leaves out revenue is worse than one that fails.

Sources: Feathers, *Working Effectively with Legacy Code* (characterization tests, p. 186); Clean Code p. 45 (output arguments); Seemann, "Impureim sandwich"; Wlaschin, "Against Railway-Oriented Programming" (fail fast).