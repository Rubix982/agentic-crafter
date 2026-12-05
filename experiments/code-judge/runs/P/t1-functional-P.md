## Main design decisions and trade-offs

1. **Changing the input (`o['total'] = total`).** Pure functions are easier to test, but some other code may read `order['total']` later. If I removed it without checking, something far away could break. I kept it in one marked line. Search for anything that reads `order['total']`, and if nothing does, delete it.
2. **Reporting skipped orders.** The choices are `print`, `logging`, or returning the list. Returning it changes the function's signature, so every caller would need updating. `logging` keeps the signature and works with Flask's logger. The catch: your log config might hide INFO messages that `print` used to show on stdout.
3. **Looking up customers.** The nested loop costs O(orders × customers). A dict lookup costs O(1). One subtlety: if two customers share an ID, the loop picked the *first* one, while a dict comprehension picks the *last*. Using `setdefault` keeps first-wins.
4. **How functional to go.** `functools.reduce` with immutable dict merges is the purist version, but it's harder for a two-person team to read than a short loop. I used small pure helpers and comprehensions for most of it, and a plain loop for the totals. Only local variables get changed, never shared data.
5. **Discount per line or per order.** These are the same in maths, but with floats `sum(p*0.9)` and `sum(p)*0.9` can differ in the last digits. I kept the per-line discount so the output matches the old version exactly.
6. **Dicts or dataclasses.** Dataclasses would be clearer, but switching would touch every caller. That's a separate change.

## Refactor

```python
import logging

log = logging.getLogger(__name__)

GOLD_DISCOUNT = 0.9


def index_by_id(customers):
    index = {}
    for c in customers:
        index.setdefault(c['id'], c)  # first match wins, like the old scan
    return index


def line_price(line, customer):
    price = line['unit_price'] * line['qty']
    return price * GOLD_DISCOUNT if customer['tier'] == 'gold' else price


def order_total(order, customer):
    return sum(line_price(line, customer) for line in order['lines'])


def partition_billable(orders, customers_by_id):
    """Split orders into (order, customer) pairs and skipped order ids."""
    billable, skipped = [], []
    for o in orders:
        cust = (None if o['status'] == 'cancelled'
                else customers_by_id.get(o['customer_id']))
        if cust is None:
            skipped.append(o['id'])
        else:
            billable.append((o, cust))
    return billable, skipped


def summarize(priced):
    """(customer, total) pairs -> {customer_id: {name, orders, revenue}}"""
    result = {}
    for cust, total in priced:
        entry = result.setdefault(
            cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0})
        entry['orders'] += 1
        entry['revenue'] += total
    return result


def monthly_summary(orders, customers, month):
    in_month = [o for o in orders if o['date'].month == month]
    billable, skipped = partition_billable(in_month, index_by_id(customers))

    priced = [(o, cust, order_total(o, cust)) for o, cust in billable]
    for o, _, total in priced:
        o['total'] = total  # legacy side effect; delete once nothing reads it

    log.info("skipped %d orders", len(skipped))
    return summarize((cust, total) for _, cust, total in priced)
```

The signature, the result and its key order are all unchanged. Cancelled orders still skip the customer lookup, so a cancelled order with no `customer_id` won't raise an error. The pricing and grouping functions are now pure, so you can unit-test them without fixtures for the whole function.

## Problems I left alone but you should fix

- **The year is ignored.** `date.month == month` matches December of *every* year. You probably want a `year` parameter. That changes behaviour, so it should be its own commit.
- **Money is stored as floats.** Multiplying floats by `0.9` gives amounts like `89.99999999`. Invoices should use `Decimal`, rounded once at a defined point.
- **Write tests first.** Before merging, lock in the current output with a few test cases: a gold customer, a cancelled order, an unknown customer and an order from another month. Run them against both versions. I haven't run this code, so those tests are what show the behaviour is the same.