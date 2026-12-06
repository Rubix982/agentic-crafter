Below, the pricing, filtering and summing are pure functions that change nothing they're given. The printing and the write-back to `order['total']` now happen in one thin wrapper. Callers get the same signature, the same dict and the same output.

```python
def index_customers(customers):
    # reversed() so the first customer with a given id wins, as the old loop did
    return {c['id']: c for c in reversed(customers)}


def order_total(order, customer):
    rate = 0.9 if customer['tier'] == 'gold' else 1
    # discount per line, as before, so float results match exactly
    return sum(line['unit_price'] * line['qty'] * rate for line in order['lines'])


def build_summary(orders, customers, month):
    """Pure: returns (summary, [(order, total)], skipped_ids). Changes nothing."""
    by_id = index_customers(customers)
    in_month = [o for o in orders if o['date'].month == month]

    def billable(o):
        return o['status'] != 'cancelled' and o['customer_id'] in by_id

    priced = [(o, order_total(o, by_id[o['customer_id']]))
              for o in in_month if billable(o)]
    skipped = [o['id'] for o in in_month if not billable(o)]

    summary = {}
    for o, total in priced:
        cust = by_id[o['customer_id']]
        prev = summary.get(cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0})
        summary[cust['id']] = {**prev,
                               'orders': prev['orders'] + 1,
                               'revenue': prev['revenue'] + total}
    return summary, priced, skipped


def monthly_summary(orders, customers, month):
    summary, priced, skipped = build_summary(orders, customers, month)
    for order, total in priced:  # kept: callers may read order['total']
        order['total'] = total
    print(f"skipped {len(skipped)} orders")
    return summary
```

Notes:

- The `summary` dict is built locally and never escapes half-built, so `build_summary` is still pure from the outside. You could fold it with `functools.reduce` and `{**acc, ...}`, but that copies the whole dict for every order and reads worse in Python.
- The customer lookup is now a dict instead of a loop inside a loop. It's simpler code, not a speed project. The `reversed()` keeps the old rule that the first matching customer wins when ids repeat.
- Revenue is added in the same order as before, so float sums match to the last bit.
- The summary keys still appear in the order customers were first billed.
- You can now test `build_summary` directly with plain lists. You don't need to capture stdout or check for mutated inputs.

**Before you swap it in:** there are probably no tests yet. Write one or two tests that record what the old function actually does, then run the new one against them. Use a gold customer with prices like 19.99 so the float behaviour is fixed in place, and check `order['total']` afterwards. Treat anything odd those tests turn up as a separate fix, not part of this refactor.

**Problems I found but didn't change.** Each one changes what callers see, so take or leave them one at a time:

1. **The month check ignores the year.** Once there's more than a year of data, the December summary includes every December. Fix: add a `year` parameter and filter on `(o['date'].year, o['date'].month) == (year, month)`. This changes the signature, so update the callers too.
2. **Money is stored as floats.** `19.99 * 0.9` doesn't come out to an exact number of cents, and invoices will show it. Fix: use `Decimal` prices and `Decimal('0.9')`, rounding with `quantize(Decimal('0.01'))` at one agreed point (per line or per order). Totals will become `Decimal`, so check the templates and JSON output.
3. **It writes into the caller's data.** The `order['total'] = total` write-back exists only because the old code did it. Search for anything that reads `order['total']`. If nothing does, delete that loop, and the only side effect left is the print.
4. **It prints instead of logging.** In Flask, `print` goes to stdout and is usually lost. Fix: use `current_app.logger.info(...)`, or return `skipped` so the view can show which orders were left out. Today only the count is reported, never the ids.
5. **Missing fields crash it.** A missing key (an order without `lines`, a customer without `tier`) raises `KeyError`, both before and after this change. If this data comes from forms or an import, check it once when it comes in, not inside this function.

Sources: Seemann, "Impureim sandwich" (side effects at the edges, a pure function in the middle); Feathers, *Working Effectively with Legacy Code*, p. 186 (tests that record current behaviour before you refactor).