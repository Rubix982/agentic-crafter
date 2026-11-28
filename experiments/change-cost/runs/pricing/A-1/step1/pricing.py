"""Order pricing: totals and printable receipts.

An order is a dict such as::

    {"customer": "regular" | "member",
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
CUSTOMER_TYPES = ("regular", "member")


class _Breakdown(NamedTuple):
    line_amounts: List[Decimal]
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


def _price(order):
    """Compute every amount once so totals and receipts always agree."""
    customer = _customer_type(order)

    line_amounts = [_line_amount(line) for line in order["lines"]]
    subtotal = _to_cents(sum(line_amounts, ZERO))

    if customer == "member":
        discount = _to_cents(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = ZERO
    else:
        discount = ZERO
        if subtotal >= FREE_SHIPPING_THRESHOLD:
            shipping = ZERO
        else:
            shipping = STANDARD_SHIPPING

    total = _to_cents(subtotal - discount + shipping)
    return _Breakdown(line_amounts, subtotal, discount, shipping, total)


def order_total(order):
    """Return the order total (subtotal - discount + shipping) as a Decimal.

    Raises ValueError for an unknown customer type.
    """
    return _price(order).total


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
