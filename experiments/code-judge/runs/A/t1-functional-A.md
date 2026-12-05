The main fix is to split out pure helpers, replace the nested customer search with a dict lookup, and stop mutating the caller's data. I kept the original's results the same in a few places where a naive rewrite would quietly change them.

```python
import logging

logger = logging.getLogger(__name__)

GOLD_PRICE_FACTOR = 0.9


def line_total(line, tier):
    price = line['unit_price'] * line['qty']
    return price * GOLD_PRICE_FACTOR if tier == 'gold' else price


def order_total(order, customer):
    return sum(line_total(line, customer['tier']) for line in order['lines'])


def monthly_summary(orders, customers, month):
    # reversed() so the first customer with a given id wins, like the original loop
    customers_by_id = {c['id']: c for c in reversed(customers)}

    in_month = [o for o in orders if o['date'].month == month]
    billable = [
        (o, customers_by_id[o['customer_id']])
        for o in in_month
        if o['status'] != 'cancelled' and o['customer_id'] in customers_by_id
    ]

    summary = {}
    for order, cust in billable:
        entry = summary.setdefault(
            cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0}
        )
        entry['orders'] += 1
        entry['revenue'] += order_total(order, cust)

    logger.info("skipped %d orders", len(in_month) - len(billable))
    return summary
```

**What changed and why**

- **Pricing logic is in pure functions.** `line_total` and `order_total` depend only on their inputs, so you can test the gold discount without building orders and customers.
- **Customer lookup is a dict.** It was O(orders × customers) and is now O(1) per order. Because of `reversed(...)`, if two customers share an id, the first one still wins, as in the original `break`. A plain dict comprehension would pick the last one.
- **Filtering is a pipeline.** You can read the order of steps (month, then cancelled or unknown customer) directly from the code. The skip count is now just `len(in_month) - len(billable)`, so there's no separate list to maintain.
- **Aggregation is still a small loop.** I left it as a loop on purpose. A `functools.reduce` version would be "more functional" but harder for a two-person team to read. The mutation stays local to `summary`, so callers can't see it.
- **Numbers are identical.** The discount is still applied per line and lines and orders are summed in the same order. Floating-point results match the old code exactly, and the output dict's key order (first appearance) is unchanged.

**Two behavior changes to check before merging**

1. **`o['total'] = total` is gone.** The old function wrote a total back into each order dict as a hidden side effect. Search the codebase for `['total']` and `.get('total')`. If something reads it later (a template, an email, a CSV export), compute it where it's needed with `order_total(order, customer)`, or have `monthly_summary` also return `{order['id']: total}`. Don't add the mutation back.
2. **`print` is now `logger.info`.** Under Flask, `print` goes to stdout in some setups and nowhere in others. If something relies on that output, keep the `print`. Otherwise logging is the better choice.

**An existing bug I didn't fix**

`o['date'].month == month` ignores the year, so December 2025 and December 2026 orders get merged. I left this alone because fixing it changes the function's signature and results. It's probably worth a separate change that passes `year, month` (or a start/end date range).

**How to land it safely**

Before deleting the old version, write a quick comparison test. Run both functions on a fixture with:
- a gold customer and a regular one
- a cancelled order
- an order whose customer doesn't exist
- an order from another month
- a duplicate customer id

Then assert the two outputs are equal. Once that passes, delete the old function and keep unit tests for `line_total` and `order_total`.