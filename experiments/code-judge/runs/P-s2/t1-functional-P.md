## Design decisions and trade-offs

1. **Side effects or purity.** The function writes `o['total']` into the caller's orders and calls `print`. A pure function is easier to test, but a template or caller might read `o['total']`. **Choice:** a pure core (`build_summary`) plus a thin wrapper that keeps the old contract. Once a grep for `['total']` shows nobody uses it, delete the wrapper.

2. **Customer lookup: nested scan or dict.** A dict turns O(orders × customers) into O(orders + customers) and is easier to read. One catch: if two customers share an ID, a plain dict comprehension keeps the *last* one, but the old scan used the *first*. `reversed()` keeps the old behaviour. It needs a list, not a generator.

3. **How functional to go.** `functools.reduce` or `itertools.groupby` would make the aggregation look functional. But `groupby` needs the data sorted first, and `reduce` over nested dicts is hard to read. **Choice:** small pure helpers and one plain loop that only changes its own local dicts. It's pure from the outside and easy to read inside.

4. **Skipped orders: print, return or log.** Returning the IDs makes them testable, and logging suits a Flask app. The core returns them and the wrapper logs them. Swapping `print` for `logging` is the only visible change.

5. **Return shape.** Dataclasses would be neater, but they would break templates or JSON code that expect dicts. I kept dicts.

6. **Discount maths.** Applying 0.9 once to the subtotal is cleaner, but with floats it can differ slightly from discounting each line. I kept the per-line version (multiply each line by 1 or 0.9), so the output matches the old code exactly.

**Flagged but not changed.** These would change behaviour, so you two should decide:
- `o['date'].month == month` ignores the year, so December 2025 and December 2026 get added together. This is probably a bug; pass `year` as well.
- Storing money as floats will drift by fractions of a cent. Use `Decimal` and round once at the end.

## Refactor

```python
import logging

log = logging.getLogger(__name__)


def discount_factor(customer):
    return 0.9 if customer['tier'] == 'gold' else 1


def order_total(order, customer):
    factor = discount_factor(customer)
    return sum(l['unit_price'] * l['qty'] * factor for l in order['lines'])


def index_customers(customers):
    # reversed(): first duplicate id wins, matching the old linear scan
    return {c['id']: c for c in reversed(customers)}


def build_summary(orders, customers, month):
    """Pure: returns (summary, totals_by_order_id, skipped_ids). Mutates no inputs."""
    by_id = index_customers(customers)
    summary, totals, skipped = {}, {}, []

    for o in (o for o in orders if o['date'].month == month):
        cust = by_id.get(o['customer_id'])
        if o['status'] == 'cancelled' or cust is None:
            skipped.append(o['id'])
            continue

        total = order_total(o, cust)
        totals[o['id']] = total

        entry = summary.setdefault(
            cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0}
        )
        entry['orders'] += 1
        entry['revenue'] += total

    return summary, totals, skipped


def monthly_summary(orders, customers, month):
    """Legacy wrapper: same signature and o['total'] side effect as before."""
    summary, totals, skipped = build_summary(orders, customers, month)
    for o in orders:
        if o['id'] in totals:
            o['total'] = totals[o['id']]
    log.info("skipped %d orders", len(skipped))
    return summary
```

## Why this shape

- **Each rule has one home.** The discount rule lives in `discount_factor`, so adding a "silver" tier means changing one line.
- **Easy to test.** `order_total` and `build_summary` need no fixtures or mocks: pass in plain dicts and check the result. Write a few tests for the core before deleting the old function. Cover a cancelled order, an unknown customer, a gold customer and an order from another month.
- **Easy to read.** The main loop now reads like the business rule: filter by month, skip bad orders, total up, add to the customer.
- **Easy to remove.** The wrapper keeps the old behaviour on purpose and in one place. When nothing reads `o['total']` any more, callers can switch to `build_summary` and the wrapper can go.

One assumption: order IDs are unique. `totals` is keyed by order ID, so duplicate IDs would overwrite each other. If that can happen, key by position or return `(order, total)` pairs instead.