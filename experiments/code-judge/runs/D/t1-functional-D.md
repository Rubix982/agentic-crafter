I've pulled the logic into a pure core and left the two side effects in a thin wrapper that keeps the old signature. The side effects are writing `o['total']` back onto the caller's orders and printing. Behaviour is deliberately unchanged, bugs included. The fixes are listed separately below.

```python
def line_price(line, tier):
    price = line['unit_price'] * line['qty']
    return price * 0.9 if tier == 'gold' else price

def bill(order, customers_by_id):
    """(customer, total) for a billable order, or None if skipped."""
    if order['status'] == 'cancelled':
        return None
    cust = customers_by_id.get(order['customer_id'])
    if cust is None:
        return None
    return cust, sum(line_price(l, cust['tier']) for l in order['lines'])

def per_customer(billed):
    groups = {}  # fresh and local: nobody else can see it change
    for _, cust, total in billed:
        groups.setdefault(cust['id'], (cust['name'], []))[1].append(total)
    return {cid: {'name': name, 'orders': len(ts), 'revenue': sum(ts)}
            for cid, (name, ts) in groups.items()}

def summarize(orders, customers, month):
    """Pure: no I/O, mutates nothing."""
    by_id = {c['id']: c for c in reversed(customers)}  # first match wins, as before
    outcomes = [(o, bill(o, by_id)) for o in orders if o['date'].month == month]
    skipped = [o['id'] for o, r in outcomes if r is None]
    billed = [(o, *r) for o, r in outcomes if r is not None]
    return per_customer(billed), billed, skipped

def monthly_summary(orders, customers, month):
    summary, billed, skipped = summarize(orders, customers, month)
    for order, _, total in billed:
        order['total'] = total  # callers may rely on this
    print(f"skipped {len(skipped)} orders")
    return summary
```

**Notes**
- Customers are now looked up in a dict, so the work grows with orders plus customers, not orders times customers.
- The discount is still applied per line, and each total is still a sum from 0 in the same order. That keeps the float results identical to the old loop.
- `per_customer` fills a local dict rather than using `reduce` with dict copies. In Python, copying on every step gets slow as orders grow, and it's harder to read. Since the dict never leaves the function, the change can't leak. That's my judgement; a stricter functional style would use the fold anyway.

**Before you swap it in:** there are no tests, so record what the old code does first. Run the old function on a fixture with:
- gold and non-gold customers
- a cancelled order
- an order whose customer doesn't exist
- an order from another month
- a duplicate customer id

Save the summary, each `o['total']` and the printed count. Then check the new version gives the same results. After that, `summarize` can be tested directly, without capturing stdout or checking whether the inputs were changed.

**Separate fixes (take or leave each one):**

1. **The month check ignores the year.** March 2025 orders show up in the March 2026 summary. Pass `year` as well and filter on `(o['date'].year, o['date'].month)`. This changes the signature, so callers need updating.
2. **Money is stored as floats.** Multiplying floats by 0.9 can leave totals a cent off on invoices. Use `Decimal` and round to cents with a clear rule. Check with whoever owns billing whether rounding happens per line or per order.
3. **It changes the caller's `orders`.** Search the code for reads of `['total']`. If nothing reads it, delete that loop and `monthly_summary` has no side effects left except logging. If something does read it, have that code use the totals in `billed` instead.
4. **`print`.** Under gunicorn this goes to stdout and is easy to lose. Use `current_app.logger.info` instead.
5. **Two kinds of skip are lumped together.** Cancelled orders are normal. An order pointing at a customer who doesn't exist means bad data. Log those separately as warnings with their ids; `bill` already returns None for them, so it's a small change.

Sources: Seemann, "Impureim sandwich" (pure core, side effects at the edges); Feathers, *Working Effectively with Legacy Code* (recording current behaviour before a refactor).