I refactored it into a **pure core** that does the calculation and a **thin wrapper** that keeps the original side effects. Callers see the same return value, the same `print`, and the same `o['total']` updates.

```python
GOLD_DISCOUNT = 0.9

def line_price(line, tier):
    price = line['unit_price'] * line['qty']
    return price * GOLD_DISCOUNT if tier == 'gold' else price

def order_total(order, customer):
    # Discount per line, summed in order, so the float results match the old code exactly
    return sum(line_price(line, customer['tier']) for line in order['lines'])

def billable_customer(order, customers_by_id):
    if order['status'] == 'cancelled':
        return None
    return customers_by_id.get(order['customer_id'])

def summarize(priced):
    summary = {}
    for _, cust, total in priced:
        entry = summary.setdefault(
            cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0})
        entry['orders'] += 1
        entry['revenue'] += total
    return summary

def summarize_month(orders, customers, month):
    """Pure: no I/O, no mutation. Returns (summary, [(order, total)], skipped_ids)."""
    # reversed() makes the first match win, like the old linear search
    by_id = {c['id']: c for c in reversed(customers)}
    in_month = [o for o in orders if o['date'].month == month]
    matched = [(o, billable_customer(o, by_id)) for o in in_month]
    skipped = [o['id'] for o, c in matched if c is None]
    priced = [(o, c, order_total(o, c)) for o, c in matched if c is not None]
    return summarize(priced), [(o, t) for o, _, t in priced], skipped

def monthly_summary(orders, customers, month):
    """Same behaviour as before, including the side effects."""
    summary, priced, skipped = summarize_month(orders, customers, month)
    for order, total in priced:
        order['total'] = total  # callers may rely on this (see below)
    print(f"skipped {len(skipped)} orders")
    return summary
```

## What stays the same
- **Return value:** same keys, same insertion order and the same numbers. The gold discount still applies per line rather than to the order total, and totals add up in the same sequence. With floats, changing either of those could shift the result by a cent.
- **Skipped orders:** cancelled orders and orders with an unknown customer, in the same order as before. Orders from other months still aren't counted.
- **Duplicate customer IDs:** the first match still wins, because of `reversed()`. A plain dict comprehension would quietly switch to the last match.
- **Side effects:** the `print` and the `o['total']` mutation still happen, but only in the wrapper.

## What's better
- **Each piece does one thing.** `line_price`, `order_total` and `billable_customer` can each be tested without fixtures. `summarize_month` can be tested without capturing stdout or checking whether the inputs changed.
- **Faster customer lookup:** O(orders + customers) instead of O(orders × customers).
- **`summarize` still uses a small loop.** Doing this with `reduce` or `groupby` makes it harder to read, and the mutation only touches a local dict.

## I couldn't test it
I wrote a randomized test comparing the old and new versions (return value, key order, mutated orders and stdout), but the sandbox blocked it. The equivalence above comes from reading the code carefully, so run that kind of comparison before merging. Copy the old function into a test, `deepcopy` the inputs for both versions and assert they match.

## Issues I left alone because they would change behaviour
1. **The year is ignored.** `o['date'].month == month` puts December 2025 and December 2026 in the same summary. That's probably a bug. Pass a `year` (or a date range) and filter on both.
2. **Money is stored as floats.** `price * 0.9` gives rounding errors. Use `Decimal` and round per line (or at whatever point your accounting rules say).
3. **`o['total']` mutation:** your workspace is empty here, so I couldn't search for callers. Run `grep -rn "\['total'\]"`. If nothing reads it, delete that loop. If something does, have that code use the `(order, total)` pairs from `summarize_month` instead of relying on a hidden side effect.
4. **`print` in a Flask app:** use `logging.getLogger(__name__).info(...)` so the message ends up in your logs. Better yet, return `skipped` and let the view decide what to do with it. The skipped IDs are probably more useful than the count.
5. **`customers` must be a list** (or another sequence) because of `reversed()`. The old code effectively needed this too, since it scanned `customers` again for every order.

I'd do 1 and 2 as separate PRs so this refactor stays a no-behaviour-change diff that's easy to review.