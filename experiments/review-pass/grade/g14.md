**Request changes.** The discount math is mostly fine. The problem is where the side effects run.

1. **The effects fire on every quote, not on every discount.** `calculate_quote` runs on every cart change, every PDF and at checkout. A customer with a cart over 5000 who edits quantities sends an analytics event, writes an audit row and may email sales on each edit. The audit table fills with discounts nobody received (abandoned carts). `volume_discount_applied` ends up counting page views, not orders. Sales get the same email many times.

2. **Pricing now breaks when mail or the database does.** If `db.save` or `email.send` raises or is slow, the quote page fails or hangs, and so does checkout. Computing a price shouldn't depend on the mail server being up.

3. **Money arithmetic.** If `price` is a `Decimal`, `subtotal * 0.1` raises `TypeError`. If it's a `float`, amounts like `500.00000000001` flow into tax and the audit. Use `Decimal("0.10")` and round to cents.

4. **Price cliff.** A 5000.00 cart totals 5000, but a 5000.01 cart totals 4500.01 (before tax), so adding a cheap item cuts the bill by about 500. If that's not intended, discount only the amount above 5000, or use tiers. Also confirm with product whether exactly 5000 qualifies (`>` vs `>=`).

5. **No tests.** Pin 5000 and 5000.01, check that tax is charged on the discounted amount, and check that computing a quote sends and saves nothing.

**Suggested shape:** keep `calculate_quote` a calculation that only returns a result. Record the discount once, at checkout, after the order is saved, and pass the collaborators in rather than using module globals:

```python
VOLUME_THRESHOLD = Decimal("5000")
VOLUME_RATE = Decimal("0.10")
ALERT_ABOVE = Decimal("1000")
CENT = Decimal("0.01")

def calculate_quote(cart, customer):
    subtotal = sum(i.price * i.qty for i in cart.items)
    discount = Decimal("0")
    if subtotal > VOLUME_THRESHOLD:
        discount = (subtotal * VOLUME_RATE).quantize(CENT)
    tax = (subtotal - discount) * customer.tax_rate
    return Quote(subtotal=subtotal, discount=discount, tax=tax,
                 total=subtotal - discount + tax)

# checkout, after the order is saved
def record_volume_discount(order, quote, customer, audit, analytics, notifier):
    if not quote.discount:
        return
    audit.save(DiscountAudit(order_id=order.id, customer_id=customer.id,
                             amount=quote.discount))
    analytics.track("volume_discount_applied",
                    customer_id=customer.id, amount=quote.discount)
    if quote.discount > ALERT_ABOVE:
        notifier.enqueue(...)  # queued: a mail outage can't block checkout
```

Keying the audit row on `order_id` means a retried checkout writes one row, not two. Because the calculation has no side effects, it can be tested with plain values and no mocks. The recording step can be tested with simple fakes that collect what was saved and sent.

Sources: Seemann, "Impureim sandwich"; Clean Code pp. 44–45 (no side effects, command–query separation) and p. 157 (passing dependencies in).