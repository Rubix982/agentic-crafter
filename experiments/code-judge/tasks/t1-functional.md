We're two developers on a small Flask app. This function builds the monthly invoice summary and has grown hard to follow. Make it more functional.

```python
def monthly_summary(orders, customers, month):
    result = {}
    skipped = []
    for o in orders:
        if o['date'].month != month:
            continue
        if o['status'] == 'cancelled':
            skipped.append(o['id'])
            continue
        cust = None
        for c in customers:
            if c['id'] == o['customer_id']:
                cust = c
                break
        if cust is None:
            skipped.append(o['id'])
            continue
        total = 0
        for line in o['lines']:
            price = line['unit_price'] * line['qty']
            if cust['tier'] == 'gold':
                price = price * 0.9
            total += price
        o['total'] = total
        if cust['id'] not in result:
            result[cust['id']] = {'name': cust['name'], 'orders': 0, 'revenue': 0}
        result[cust['id']]['orders'] += 1
        result[cust['id']]['revenue'] += total
    print(f"skipped {len(skipped)} orders")
    return result
```
