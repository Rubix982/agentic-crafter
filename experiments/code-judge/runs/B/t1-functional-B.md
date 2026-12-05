I checked the brain's cards on where state lives, keeping side effects at the edges, loops and early exits, function size, and changing untested code.

## What makes it hard to follow

- **It changes its input.** `o['total'] = total` writes into the caller's data. Clean Code (p. 45) says a function shouldn't change its arguments, and SICP (§3.1.3) says the functional fix is to compute new values instead.
- **It does I/O in the middle of the logic.** The `print` sits inside the calculation. Seemann's "impure/pure/impure sandwich" says to read the data first, compute with pure functions, then do the I/O.
- **One loop does four jobs.** It filters, looks up the customer, prices the order and adds up totals, all through shared variables.
- **It searches the customer list once per order.** A dict lookup is clearer, and the speedup is a bonus. Pike's Rule 5 says to pick the right data structure and the code becomes obvious. This doesn't need measuring first, because it makes the code simpler, not fancier.

## First, record what it does now

There are no tests, so write a few **characterization tests** before changing anything (Feathers, p. 186). They record what the code actually does, oddities included:

- `month` ignores the year, so January 2025 and January 2026 orders are counted together. That's probably a bug.
- If two customers share an id, the first one in the list wins.
- Revenue is a float, and the gold discount is applied to each line separately.
- Result keys are in the order each customer first appears.
- Any caller that reads `order['total']` afterwards.

Keep these behaviours for now. Fixing the year bug and moving to `Decimal` should be separate commits, so a test that changes shows a decision you made on purpose.

## The refactor

```python
GOLD_FACTOR = 0.9

def order_total(order, customer):
    factor = GOLD_FACTOR if customer['tier'] == 'gold' else 1
    return sum(l['unit_price'] * l['qty'] * factor for l in order['lines'])

def billable_orders(orders, customers, month):
    """Pure: (order, customer) pairs to bill, and ids of skipped orders."""
    by_id = {c['id']: c for c in reversed(customers)}  # first match wins, as before
    in_month = [o for o in orders if o['date'].month == month]

    def billable(o):
        return o['status'] != 'cancelled' and o['customer_id'] in by_id

    pairs = [(o, by_id[o['customer_id']]) for o in in_month if billable(o)]
    skipped = [o['id'] for o in in_month if not billable(o)]
    return pairs, skipped

def summarize(pairs):
    """Pure: order count and revenue per customer, in first-seen order."""
    groups = {}
    for order, cust in pairs:
        groups.setdefault(cust['id'], (cust, []))[1].append(order_total(order, cust))
    return {cid: {'name': c['name'], 'orders': len(ts), 'revenue': sum(ts)}
            for cid, (c, ts) in groups.items()}

def monthly_summary(orders, customers, month):
    """Thin outer layer: the only part with side effects."""
    pairs, skipped = billable_orders(orders, customers, month)
    print(f"skipped {len(skipped)} orders")  # later: current_app.logger.info
    return summarize(pairs)
```

## Notes

- **It's meant to give exactly the same results.** The discount is still applied per line, and the sums add the same values in the same order, so the float results should be identical. `reversed` keeps the first-match rule for duplicate ids. Your characterization tests should pass without edits.
- **`o['total']` is gone.** That's the one deliberate change in behaviour. Search the code for `['total']`. If a template or caller uses it, have `summarize` return per-order totals instead of writing them into the input.
- **`summarize` still changes a dict, but only one it just created.** That follows Refactoring's approach of keeping mutation local, not SICP's rule of no assignment at all. In Python that's the right trade: Python doesn't optimise tail calls, so a recursive version could hit the recursion limit on a busy month, and `functools.reduce` over nested dicts reads worse. It's my judgment, not something the books say about Python.
- **The books disagree on function size.** Clean Code would split this into even smaller functions, while Carmack would inline functions that have only one caller. I split it where each piece does one nameable job, which is SICP's test (§1.1.8): which orders count, what one order costs, and how they add up.

**What you gain:** the three pure functions take plain dicts and return plain values, so you can test them without Flask, a request context or capturing `print`. `monthly_summary` is now a three-line wrapper, and it's the only part that touches the outside world.