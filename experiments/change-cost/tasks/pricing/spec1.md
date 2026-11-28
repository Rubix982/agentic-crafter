# Order pricing

Write a Python module `pricing.py` (standard library only) with two functions.

An order is a dict:

    {"customer": "regular" | "member",
     "lines": [{"sku": "A1", "unit_price": "12.50", "qty": 2}, ...]}

Prices are strings; use `decimal.Decimal` for money. Round money to cents with ROUND_HALF_UP.

## `order_total(order) -> Decimal`

1. Subtotal: the sum of unit_price × qty over all lines.
2. Discount: members get 10% off the subtotal. Regular customers get no discount.
3. Shipping: free for members. For regular customers, free when the subtotal is 100.00 or more, otherwise 5.00.
4. Total: subtotal − discount + shipping.
5. An unknown customer type raises `ValueError`.

## `receipt_lines(order) -> list[str]`

One line per order line, then four summary lines, all amounts with two decimals:

    A1 x 2 @ 12.50 = 25.00
    Subtotal: 25.00
    Discount: 0.00
    Shipping: 5.00
    Total: 30.00

Also write unit tests for your module in `test_pricing.py` (unittest).
