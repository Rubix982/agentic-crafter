"""Order pricing: the total of an order, the lines of its receipt, and the
discount on each order line.

An order is a plain dict:

    {"customer": "regular" | "member" | "wholesale",
     "lines": [{"sku": "A1", "unit_price": "12.50", "qty": 2}, ...]}

All public functions run the same pricing step, so a receipt's Total line
always equals order_total() for the same order, and a wholesale receipt's
Discount line always equals the sum of discount_breakdown().
"""

from decimal import ROUND_HALF_UP, Decimal
from typing import NamedTuple

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
MEMBER_DISCOUNT_RATE = Decimal("0.10")
FREE_SHIPPING_FROM = Decimal("100.00")
FLAT_SHIPPING = Decimal("5.00")
WHOLESALE_DISCOUNT_RATE = Decimal("0.20")
WHOLESALE_MIN_QTY = 10
WHOLESALE_SHIPPING = Decimal("15.00")
CUSTOMER_TYPES = ("regular", "member", "wholesale")


def _cents(amount: Decimal) -> Decimal:
    """Round a money amount to cents, halves rounding up."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


class _Line(NamedTuple):
    sku: str
    unit_price: Decimal
    qty: int

    @property
    def amount(self) -> Decimal:
        """unit_price x qty in cents: the amount shown on the receipt line."""
        return _cents(self.unit_price * self.qty)


class _Pricing(NamedTuple):
    lines: list[_Line]
    line_discounts: list[Decimal]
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


def _line_discount(customer: str, line: _Line) -> Decimal:
    """The discount on one order line, in cents."""
    if customer == "member":
        return _cents(line.amount * MEMBER_DISCOUNT_RATE)
    if customer == "wholesale" and line.qty >= WHOLESALE_MIN_QTY:
        return _cents(line.amount * WHOLESALE_DISCOUNT_RATE)
    return ZERO


def _price(order: dict) -> _Pricing:
    customer, lines = _parse(order)
    line_discounts = [_line_discount(customer, line) for line in lines]
    subtotal = _cents(sum((line.unit_price * line.qty for line in lines), ZERO))
    if customer == "member":
        # Taken on the subtotal, not summed from line_discounts, so the two
        # can differ by rounding (10% of 10.05 + 10.05 is 2.01, not 1.01 + 1.01).
        discount = _cents(subtotal * MEMBER_DISCOUNT_RATE)
        shipping = ZERO
    elif customer == "wholesale":
        discount = sum(line_discounts, ZERO)
        shipping = WHOLESALE_SHIPPING
    else:  # "regular"
        discount = ZERO
        shipping = ZERO if subtotal >= FREE_SHIPPING_FROM else FLAT_SHIPPING
    total = subtotal - discount + shipping
    return _Pricing(lines, line_discounts, subtotal, discount, shipping, total)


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
        f"{line.sku} x {line.qty} @ {_cents(line.unit_price)} = {line.amount}"
        for line in pricing.lines
    ]
    return item_lines + [
        f"Subtotal: {pricing.subtotal}",
        f"Discount: {pricing.discount}",
        f"Shipping: {pricing.shipping}",
        f"Total: {pricing.total}",
    ]


def discount_breakdown(order: dict) -> list[Decimal]:
    """Return the discount on each order line, in cents, in line order.

    Regular: 0.00 on every line. Member: 10% of each line's amount.
    Wholesale: 20% of the amount of each line with qty 10 or more, else 0.00.
    A member's per-line discounts can sum to a cent more or less than the
    receipt's Discount, which is taken on the subtotal.

    Raises ValueError for an unknown customer type.
    """
    return _price(order).line_discounts
