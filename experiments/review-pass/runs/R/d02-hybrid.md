**Verdict: request changes.** The change has one real bug and one money bug, and its design will make the next pricing rule harder to add.

1. **`status = "discounted"` does nothing when the send works, and does harm when it fails.** `send()` sets `"sent"` on the very next line. If `mailer` raises, the invoice is left `"discounted"`, which is neither draft nor sent, so anything that retries or reports on drafts will miss it. Status tracks where the invoice is in its life. "Has a discount" is a pricing fact, and the LOYALTY line already records it. Delete the assignment.

2. **Money is a float, rounded with `round`.** Python rounds half to even, and on binary floats (`round(2.675, 2) == 2.67`). Discounts will be a cent off what finance calculates. Use `Decimal` with `ROUND_HALF_UP`, or integer cents. The float totals were already there, but this change is the first thing that rounds them.

3. **The total is kept in two places.** It is summed from the lines and then adjusted by hand. The next adjustment (a coupon, tax) will copy that hand edit, and the lines and total will drift apart. Make `Invoice.total` a property computed from the lines, and give `Invoice` an `add_line()` method. Then `checkout` stops writing three of the invoice's fields from outside.

4. **The rule is buried and hard to test.** `1000` and `0.05` are unnamed numbers inside a function that sends email through a global `mailer`. Testing the 999/1000 boundary means stubbing the mailer first. Move the rule into a pure function (this assumes prices are `Decimal`, because `Decimal * float` raises `TypeError`):

```python
LOYALTY_THRESHOLD = 1000
LOYALTY_RATE = Decimal("0.05")

def loyalty_discount(subtotal: Decimal, points: int) -> Decimal:
    if points < LOYALTY_THRESHOLD:
        return Decimal("0")
    return (subtotal * LOYALTY_RATE).quantize(Decimal("0.01"), ROUND_HALF_UP)
```

```python
    discount = loyalty_discount(invoice.total, customer.loyalty_points)
    if discount:
        invoice.add_line(Line("LOYALTY", 1, -discount))
    invoice.send()
```

   Later, either pass `mailer` in or send after `checkout` returns.

5. **Questions for the author or product owner:**
   - No points are ever spent, so a customer who reaches 1000 points gets 5% off every order forever. Is that intended?
   - A made-up SKU with a negative price will reach everything that reads `lines`: inventory, fulfilment, refunds, analytics. Has anyone checked those, or should `Line` say what kind of line it is?

6. **There are no tests.** At minimum, test:
   - 999 points against 1000;
   - a half-cent rounding case;
   - the total equals the sum of the lines;
   - status is `"sent"` after checkout.

Sources: change state only in the object that owns it (Clean Code, p. 45); "put things together that change together" (Refactoring, p. 67); pure logic in the middle, input and output at the edges (Seemann, "Impureim sandwich").