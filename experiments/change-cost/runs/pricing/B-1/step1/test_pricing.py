import unittest
from decimal import Decimal

from pricing import order_total, receipt_lines


def order(customer, *lines):
    """Build an order from (sku, unit_price, qty) tuples."""
    return {
        "customer": customer,
        "lines": [{"sku": s, "unit_price": p, "qty": q} for s, p, q in lines],
    }


class OrderTotalTest(unittest.TestCase):
    def test_spec_example(self):
        self.assertEqual(order_total(order("regular", ("A1", "12.50", 2))), Decimal("30.00"))

    def test_returns_decimal_in_cents(self):
        total = order_total(order("regular", ("A1", "12.50", 2)))
        self.assertIsInstance(total, Decimal)
        self.assertEqual(str(total), "30.00")

    def test_subtotal_sums_all_lines(self):
        o = order("regular", ("A1", "12.50", 2), ("B2", "3.25", 4), ("C3", "0.99", 1))
        # 25.00 + 13.00 + 0.99 = 38.99, plus 5.00 shipping
        self.assertEqual(order_total(o), Decimal("43.99"))

    def test_regular_below_threshold_pays_shipping(self):
        self.assertEqual(order_total(order("regular", ("A1", "99.99", 1))), Decimal("104.99"))

    def test_regular_at_threshold_ships_free(self):
        self.assertEqual(order_total(order("regular", ("A1", "100.00", 1))), Decimal("100.00"))

    def test_regular_above_threshold_ships_free(self):
        self.assertEqual(order_total(order("regular", ("A1", "60.00", 2))), Decimal("120.00"))

    def test_member_gets_ten_percent_off_and_free_shipping(self):
        self.assertEqual(order_total(order("member", ("A1", "25.00", 2))), Decimal("45.00"))

    def test_member_ships_free_below_threshold(self):
        self.assertEqual(order_total(order("member", ("A1", "10.00", 1))), Decimal("9.00"))

    def test_discount_rounds_half_up(self):
        # 10% of 10.05 is 1.005: half-up gives 1.01 (half-even would give 1.00).
        self.assertEqual(order_total(order("member", ("A1", "10.05", 1))), Decimal("9.04"))

    def test_subtotal_rounds_half_up(self):
        # 0.125 rounds to 0.13 (half-even would give 0.12); plus 5.00 shipping.
        self.assertEqual(order_total(order("regular", ("A1", "0.125", 1))), Decimal("5.13"))

    def test_empty_order_regular_pays_shipping_only(self):
        self.assertEqual(order_total(order("regular")), Decimal("5.00"))

    def test_empty_order_member_is_zero(self):
        self.assertEqual(order_total(order("member")), Decimal("0.00"))

    def test_unknown_customer_raises_value_error(self):
        with self.assertRaises(ValueError):
            order_total(order("vip", ("A1", "12.50", 2)))


class ReceiptLinesTest(unittest.TestCase):
    def test_spec_example(self):
        self.assertEqual(
            receipt_lines(order("regular", ("A1", "12.50", 2))),
            [
                "A1 x 2 @ 12.50 = 25.00",
                "Subtotal: 25.00",
                "Discount: 0.00",
                "Shipping: 5.00",
                "Total: 30.00",
            ],
        )

    def test_member_receipt(self):
        self.assertEqual(
            receipt_lines(order("member", ("A1", "40.00", 2), ("B2", "5", 3))),
            [
                "A1 x 2 @ 40.00 = 80.00",
                "B2 x 3 @ 5.00 = 15.00",
                "Subtotal: 95.00",
                "Discount: 9.50",
                "Shipping: 0.00",
                "Total: 85.50",
            ],
        )

    def test_amounts_always_have_two_decimals(self):
        lines = receipt_lines(order("regular", ("A1", "12.5", 1), ("B2", "7", 2)))
        self.assertEqual(lines[0], "A1 x 1 @ 12.50 = 12.50")
        self.assertEqual(lines[1], "B2 x 2 @ 7.00 = 14.00")
        self.assertEqual(lines[2], "Subtotal: 26.50")

    def test_empty_order_has_only_summary_lines(self):
        self.assertEqual(
            receipt_lines(order("regular")),
            ["Subtotal: 0.00", "Discount: 0.00", "Shipping: 5.00", "Total: 5.00"],
        )

    def test_total_line_matches_order_total(self):
        o = order("member", ("A1", "10.05", 3), ("B2", "0.33", 7))
        self.assertEqual(receipt_lines(o)[-1], f"Total: {order_total(o)}")

    def test_unknown_customer_raises_value_error(self):
        with self.assertRaises(ValueError):
            receipt_lines(order("vip", ("A1", "12.50", 2)))


if __name__ == "__main__":
    unittest.main()
