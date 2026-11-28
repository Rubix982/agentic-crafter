"""Order pricing: totals and receipt lines (see SPEC.md)."""

from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_THRESHOLD = Decimal("100.00")
STANDARD_SHIPPING = Decimal("5.00")
CUSTOMER_TYPES = ("regular", "member")


def _money(amount):
    """Round a Decimal to cents using ROUND_HALF_UP."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def _line_total(line):
    return _money(Decimal(line["unit_price"]) * line["qty"])


def _breakdown(order):
    """Return (line_totals, subtotal, discount, shipping, total), all in cents."""
    customer = order.get("customer")
    if customer not in CUSTOMER_TYPES:
        raise ValueError(f"unknown customer type: {customer!r}")

    line_totals = [_line_total(line) for line in order["lines"]]
    # Each line is rounded first, so the subtotal equals the sum of the
    # line amounts printed on the receipt.
    subtotal = _money(sum(line_totals, Decimal("0")))

    if customer == "member":
        discount = _money(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = Decimal("0.00")
    else:
        discount = Decimal("0.00")
        if subtotal >= FREE_SHIPPING_THRESHOLD:
            shipping = Decimal("0.00")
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
