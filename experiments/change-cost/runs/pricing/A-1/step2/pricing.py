"""Order pricing: totals, per-line discounts and printable receipts.

An order is a dict such as::

    {"customer": "regular" | "member" | "wholesale",
     "lines": [{"sku": "A1", "unit_price": "12.50", "qty": 2}, ...]}

All money is handled with ``decimal.Decimal`` and rounded to cents using
ROUND_HALF_UP.
"""

from decimal import Decimal, ROUND_HALF_UP
from typing import List, NamedTuple

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_THRESHOLD = Decimal("100.00")
STANDARD_SHIPPING = Decimal("5.00")
WHOLESALE_DISCOUNT_RATE = Decimal("0.20")
WHOLESALE_MIN_QTY = 10
WHOLESALE_SHIPPING = Decimal("15.00")
CUSTOMER_TYPES = ("regular", "member", "wholesale")


class _Breakdown(NamedTuple):
    line_amounts: List[Decimal]
    line_discounts: List[Decimal]
    subtotal: Decimal
    discount: Decimal
    shipping: Decimal
    total: Decimal


def _to_cents(amount):
    """Round a Decimal to cents using ROUND_HALF_UP."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def _customer_type(order):
    customer = order.get("customer")
    if customer not in CUSTOMER_TYPES:
        raise ValueError(f"unknown customer type: {customer!r}")
    return customer


def _line_amount(line):
    """unit_price x qty for one order line, rounded to cents."""
    return _to_cents(Decimal(line["unit_price"]) * line["qty"])


def _line_discount(customer, line, amount):
    """Discount on one order line (already rounded amount), rounded to cents."""
    if customer == "member":
        return _to_cents(amount * MEMBER_DISCOUNT_RATE)
    if customer == "wholesale" and line["qty"] >= WHOLESALE_MIN_QTY:
        return _to_cents(amount * WHOLESALE_DISCOUNT_RATE)
    return ZERO


def _price(order):
    """Compute every amount once so totals and receipts always agree."""
    customer = _customer_type(order)

    lines = order["lines"]
    line_amounts = [_line_amount(line) for line in lines]
    line_discounts = [
        _line_discount(customer, line, amount)
        for line, amount in zip(lines, line_amounts)
    ]
    subtotal = _to_cents(sum(line_amounts, ZERO))

    if customer == "member":
        # Members keep the original rule: 10% of the whole subtotal, rounded
        # once. Because each per-line discount is rounded separately,
        # sum(line_discounts) can differ from this by a cent or more.
        discount = _to_cents(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = ZERO
    elif customer == "wholesale":
        discount = _to_cents(sum(line_discounts, ZERO))
        shipping = WHOLESALE_SHIPPING
    else:
        discount = ZERO
        if subtotal >= FREE_SHIPPING_THRESHOLD:
            shipping = ZERO
        else:
            shipping = STANDARD_SHIPPING

    total = _to_cents(subtotal - discount + shipping)
    return _Breakdown(
        line_amounts, line_discounts, subtotal, discount, shipping, total
    )


def order_total(order):
    """Return the order total (subtotal - discount + shipping) as a Decimal.

    Raises ValueError for an unknown customer type.
    """
    return _price(order).total


def discount_breakdown(order):
    """Return the discount applied to each order line, in line order.

    Each entry is a Decimal rounded to cents:

    * regular: always 0.00
    * member: 10% of that line's amount
    * wholesale: 20% of that line's amount if its qty is 10 or more,
      otherwise 0.00

    Raises ValueError for an unknown customer type.
    """
    return list(_price(order).line_discounts)


def receipt_lines(order):
    """Return the receipt as a list of strings.

    One line per order line, followed by Subtotal, Discount, Shipping and
    Total lines. All amounts are shown with two decimals.

    Raises ValueError for an unknown customer type.
    """
    breakdown = _price(order)
    receipt = [
        "{sku} x {qty} @ {price} = {amount}".format(
            sku=line["sku"],
            qty=line["qty"],
            price=_to_cents(Decimal(line["unit_price"])),
            amount=amount,
        )
        for line, amount in zip(order["lines"], breakdown.line_amounts)
    ]
    receipt.append(f"Subtotal: {breakdown.subtotal}")
    receipt.append(f"Discount: {breakdown.discount}")
    receipt.append(f"Shipping: {breakdown.shipping}")
    receipt.append(f"Total: {breakdown.total}")
    return receipt
