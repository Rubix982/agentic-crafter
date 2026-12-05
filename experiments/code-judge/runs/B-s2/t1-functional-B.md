I checked the coding-styles cards: where-state-lives, effects-at-the-edges, repetition-and-exits, function-size, modularity-glue and changing-untested-code. Four things make this function hard to follow:

1. **`o['total'] = total` changes the caller's data.** Clean Code (p. 45) calls this a hidden side effect. It's the biggest problem here, and some caller may now depend on it.
2. **`print` sits in the middle of the logic.** Seemann's "impureim sandwich" suggests reading the inputs, computing in a pure function, then doing the side effects at the end. If the middle is pure, you can test it without Flask.
3. **One loop does four jobs:** filter by month, decide skip or bill, price the order, and add it to a customer's totals. SICP (§2.2.3) suggests writing a sequence of stages that each pass a list to the next.
4. **The inner loop has no name.** Fowler (Refactoring p. 64) says to extract code when its name says something the code doesn't. `order_total` and `line_price` do that.

**Before you refactor,** pin the current behaviour with a characterization test (Feathers, p. 186). Use a few fixtures: a gold customer, a cancelled order, an unknown customer and an order from another month. Write down two oddities as they are now, and fix them later as separate changes:
- the date check compares only the month, so December of every year counts;
- money is stored as floats.

```python
GOLD_RATE = 0.9

def line_price(line, tier):
    price = line['unit_price'] * line['qty']
    return price * GOLD_RATE if tier == 'gold' else price

def order_total(order, cust):
    return sum(line_price(line, cust['tier']) for line in order['lines'])

def billable_customer(order, customers_by_id):
    if order['status'] == 'cancelled':
        return None
    return customers_by_id.get(order['customer_id'])

def summarise(priced):
    summary = {}
    for cust, total in priced:
        entry = summary.setdefault(
            cust['id'], {'name': cust['name'], 'orders': 0, 'revenue': 0})
        entry['orders'] += 1
        entry['revenue'] += total
    return summary

def build_summary(orders, customers, month):
    """Pure: no I/O, inputs untouched."""
    by_id = {c['id']: c for c in reversed(customers)}  # first match wins, as before
    candidates = [(o, billable_customer(o, by_id))
                  for o in orders if o['date'].month == month]
    skipped = [o['id'] for o, c in candidates if c is None]
    priced = [(o, c, order_total(o, c)) for o, c in candidates if c is not None]
    summary = summarise((c, t) for _, c, t in priced)
    return summary, [(o, t) for o, _, t in priced], skipped

def monthly_summary(orders, customers, month):
    """Impure shell; same signature, so callers don't change."""
    summary, totals, skipped = build_summary(orders, customers, month)
    for order, total in totals:   # delete once no caller reads order['total']
        order['total'] = total
    print(f"skipped {len(skipped)} orders")   # better: current_app.logger.info
    return summary
```

**Design notes**

- **The write-back is still there, but you can see it.** Search the code for `['total']`. If nothing reads it, delete those two lines and the function no longer changes its inputs.
- **The output should match the old version exactly:**
  - The discount is still applied to each line before summing. Discounting the order total instead can give a slightly different float.
  - `reversed(customers)` keeps the old rule that the first matching customer wins.
  - The summary keeps the same key order.
- **`summarise` still updates a dict, on purpose.** The dict is new and local, so nothing outside can see it change until it's returned. A `reduce` that copies the dict at every step would be "purer", but it's harder to read in Python and slower. Refactoring takes this line: allow updates, but keep them local.
- **No recursion.** Python doesn't optimise tail calls, so SICP's recursive loops can hit the recursion limit on a long order list. Comprehensions and generators give the same pipeline style safely.
- **Faster lookup is a side benefit.** The old nested loop searched every customer for every order. The dict lookup removes that, but readability is the reason for the change.

**Where the schools disagree:** Carmack would say helpers like `line_price`, which are called from one place, could be put back inline. His argument is that inlining lets you see every state change in order. With the state changes gone, that argument mostly falls away. If you two prefer fewer functions, inline `line_price` into `order_total`; that's a matter of taste.

**Testing:** `build_summary` can now be tested with plain lists and no app context. Keep the characterization test running on `monthly_summary` until you've confirmed the totals still match.