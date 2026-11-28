"""Order pricing: totals, receipt lines and per-line discounts.

See SPEC.md for the original rules and CHANGE.md for the wholesale customer
type and discount_breakdown().
"""

from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_THRESHOLD = Decimal("100.00")
STANDARD_SHIPPING = Decimal("5.00")
WHOLESALE_MIN_QTY = 10
WHOLESALE_DISCOUNT_RATE = Decimal("0.20")
WHOLESALE_SHIPPING = Decimal("15.00")
CUSTOMER_TYPES = ("regular", "member", "wholesale")


def _money(amount):
    """Round a Decimal to cents using ROUND_HALF_UP."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def _customer(order):
    """Return the order's customer type, raising ValueError if unknown."""
    customer = order.get("customer")
    if customer not in CUSTOMER_TYPES:
        raise ValueError(f"unknown customer type: {customer!r}")
    return customer


def _line_total(line):
    return _money(Decimal(line["unit_price"]) * line["qty"])


def _line_discount(customer, line, amount):
    """Discount on one line whose (already rounded) amount is `amount`."""
    if customer == "member":
        return _money(amount * MEMBER_DISCOUNT_RATE)
    if customer == "wholesale" and line["qty"] >= WHOLESALE_MIN_QTY:
        return _money(amount * WHOLESALE_DISCOUNT_RATE)
    return ZERO


def _line_discounts(customer, lines, line_totals):
    return [
        _line_discount(customer, line, amount)
        for line, amount in zip(lines, line_totals)
    ]


def _breakdown(order):
    """Return (line_totals, subtotal, discount, shipping, total), all in cents."""
    customer = _customer(order)

    line_totals = [_line_total(line) for line in order["lines"]]
    # Each line is rounded first, so the subtotal equals the sum of the
    # line amounts printed on the receipt.
    subtotal = _money(sum(line_totals, Decimal("0")))

    if customer == "member":
        # SPEC.md: 10% of the subtotal, rounded once. CHANGE.md leaves this
        # unchanged, so it can differ by a cent or more from the sum of the
        # per-line entries reported by discount_breakdown().
        discount = _money(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = ZERO
    elif customer == "wholesale":
        # CHANGE.md: the discount is the total of the line discounts.
        line_discounts = _line_discounts(customer, order["lines"], line_totals)
        discount = _money(sum(line_discounts, Decimal("0")))
        shipping = WHOLESALE_SHIPPING
    else:
        discount = ZERO
        if subtotal >= FREE_SHIPPING_THRESHOLD:
            shipping = ZERO
        else:
            shipping = STANDARD_SHIPPING

    total = _money(subtotal - discount + shipping)
    return line_totals, subtotal, discount, shipping, total


def order_total(order):
    """Return the order total as a Decimal rounded to cents."""
    return _breakdown(order)[4]


def receipt_lines(order):
    """Return the receipt as a list of strings."""
    line_totals, subtotal, discount, shipping, total = _breakdown(order)
    lines = [
        f"{line['sku']} x {line['qty']} @ "
        f"{_money(Decimal(line['unit_price']))} = {amount}"
        for line, amount in zip(order["lines"], line_totals)
    ]
    lines += [
        f"Subtotal: {subtotal}",
        f"Discount: {discount}",
        f"Shipping: {shipping}",
        f"Total: {total}",
    ]
    return lines


def discount_breakdown(order):
    """Return the discount on each order line, in line order, as Decimals.

    Regular: 0.00 per line. Member: 10% of each line's amount. Wholesale:
    20% of the line's amount when its qty is 10 or more, otherwise 0.00.
    Each entry is rounded to cents with ROUND_HALF_UP.
    """
    customer = _customer(order)
    line_totals = [_line_total(line) for line in order["lines"]]
    return _line_discounts(customer, order["lines"], line_totals)
