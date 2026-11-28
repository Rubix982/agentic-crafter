"""Order pricing: the total of an order and the lines of its receipt.

An order is a plain dict:

    {"customer": "regular" | "member",
     "lines": [{"sku": "A1", "unit_price": "12.50", "qty": 2}, ...]}

Both public functions run the same pricing step, so a receipt's Total line
always equals order_total() for the same order.
"""

from decimal import ROUND_HALF_UP, Decimal
from typing import NamedTuple

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_FROM = Decimal("100.00")
FLAT_SHIPPING = Decimal("5.00")
CUSTOMER_TYPES = ("regular", "member")


def _cents(amount: Decimal) -> Decimal:
    """Round a money amount to cents, halves rounding up."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


class _Line(NamedTuple):
    sku: str
    unit_price: Decimal
    qty: int


class _Pricing(NamedTuple):
    lines: list[_Line]
    subtotal: Decimal
    discount: Decimal
    shipping: Decimal
    total: Decimal


def _parse(order: dict) -> tuple[str, list[_Line]]:
    """Check the order and convert its prices before anything is computed."""
    customer = order["customer"]
    if customer not in CUSTOMER_TYPES:
        raise ValueError(f"unknown customer type: {customer!r}")
    lines = [
        _Line(line["sku"], Decimal(line["unit_price"]), line["qty"])
        for line in order["lines"]
    ]
    return customer, lines


def _price(order: dict) -> _Pricing:
    customer, lines = _parse(order)
    subtotal = _cents(sum((line.unit_price * line.qty for line in lines), ZERO))
    if customer == "member":
        discount = _cents(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = ZERO
    else:  # "regular"
        discount = ZERO
        shipping = ZERO if subtotal >= FREE_SHIPPING_FROM else FLAT_SHIPPING
    total = subtotal - discount + shipping
    return _Pricing(lines, subtotal, discount, shipping, total)


def order_total(order: dict) -> Decimal:
    """Return subtotal - discount + shipping, in cents.

    Raises ValueError for an unknown customer type.
    """
    return _price(order).total


def receipt_lines(order: dict) -> list[str]:
    """Return one line per order line, then Subtotal, Discount, Shipping, Total.

    Raises ValueError for an unknown customer type.
    """
    pricing = _price(order)
    item_lines = [
        f"{line.sku} x {line.qty} @ {_cents(line.unit_price)}"
        f" = {_cents(line.unit_price * line.qty)}"
        for line in pricing.lines
    ]
    return item_lines + [
        f"Subtotal: {pricing.subtotal}",
        f"Discount: {pricing.discount}",
        f"Shipping: {pricing.shipping}",
        f"Total: {pricing.total}",
    ]
