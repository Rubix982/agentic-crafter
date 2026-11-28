"""Order pricing: totals and printed receipts for orders given as plain dicts.

An order looks like::

    {"customer": "regular" | "member",
     "lines": [{"sku": "A1", "unit_price": "12.50", "qty": 2}, ...]}

Money is handled as ``decimal.Decimal`` and rounded to cents with ROUND_HALF_UP.
"""

from decimal import ROUND_HALF_UP, Decimal
from typing import NamedTuple

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_THRESHOLD = Decimal("100.00")
SHIPPING_FEE = Decimal("5.00")

REGULAR = "regular"
MEMBER = "member"
CUSTOMER_TYPES = (REGULAR, MEMBER)


class _PricedLine(NamedTuple):
    sku: str
    unit_price: Decimal
    qty: int
    amount: Decimal


class _PricedOrder(NamedTuple):
    lines: list[_PricedLine]
    subtotal: Decimal
    discount: Decimal
    shipping: Decimal
    total: Decimal


def order_total(order) -> Decimal:
    """Return subtotal - discount + shipping, in cents."""
    return _price_order(order).total


def receipt_lines(order) -> list[str]:
    """Return one line per order line, then Subtotal, Discount, Shipping, Total."""
    priced = _price_order(order)
    lines = [
        f"{line.sku} x {line.qty} @ {_money(line.unit_price)} = {_money(line.amount)}"
        for line in priced.lines
    ]
    lines += [
        f"Subtotal: {_money(priced.subtotal)}",
        f"Discount: {_money(priced.discount)}",
        f"Shipping: {_money(priced.shipping)}",
        f"Total: {_money(priced.total)}",
    ]
    return lines


def _price_order(order) -> _PricedOrder:
    """Work out every amount for an order; the single source for total and receipt.

    The customer type is checked before any line is priced, so a bad order is
    rejected before anything is computed from it.
    """
    customer = _customer_type(order)
    lines = [_price_line(line) for line in order["lines"]]
    subtotal = sum((line.amount for line in lines), ZERO)
    discount = _discount(customer, subtotal)
    shipping = _shipping(customer, subtotal)
    return _PricedOrder(lines, subtotal, discount, shipping, subtotal - discount + shipping)


def _customer_type(order) -> str:
    customer = order["customer"]
    if customer not in CUSTOMER_TYPES:
        raise ValueError(f"unknown customer type: {customer!r}")
    return customer


def _price_line(line) -> _PricedLine:
    # Each line amount is rounded to cents, so the printed line amounts
    # always add up to the printed subtotal.
    unit_price = Decimal(line["unit_price"])
    qty = line["qty"]
    return _PricedLine(line["sku"], unit_price, qty, _cents(unit_price * qty))


def _discount(customer: str, subtotal: Decimal) -> Decimal:
    if customer == MEMBER:
        return _cents(subtotal * MEMBER_DISCOUNT_RATE)
    return ZERO


def _shipping(customer: str, subtotal: Decimal) -> Decimal:
    if customer == MEMBER or subtotal >= FREE_SHIPPING_THRESHOLD:
        return ZERO
    return SHIPPING_FEE


def _cents(amount: Decimal) -> Decimal:
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def _money(amount: Decimal) -> str:
    # Quantize first: Decimal's own format rounding is half-even, not half-up.
    return f"{_cents(amount):.2f}"
