import unittest
from decimal import Decimal

from pricing import order_total, receipt_lines


def order(customer, *lines):
    return {
        "customer": customer,
        "lines": [
            {"sku": sku, "unit_price": price, "qty": qty}
            for sku, price, qty in lines
        ],
    }


class OrderTotalTests(unittest.TestCase):
    def test_spec_example_regular_under_threshold(self):
        # 25.00 subtotal + 5.00 shipping
        self.assertEqual(order_total(order("regular", ("A1", "12.50", 2))),
                         Decimal("30.00"))

    def test_returns_decimal_with_cents(self):
        total = order_total(order("regular", ("A1", "12.50", 2)))
        self.assertIsInstance(total, Decimal)
        self.assertEqual(str(total), "30.00")

    def test_subtotal_sums_multiple_lines(self):
        o = order("regular", ("A1", "12.50", 2), ("B2", "3.25", 4),
                  ("C3", "0.99", 1))
        # 25.00 + 13.00 + 0.99 = 38.99, + 5.00 shipping
        self.assertEqual(order_total(o), Decimal("43.99"))

    def test_regular_free_shipping_at_exactly_100(self):
        self.assertEqual(order_total(order("regular", ("A1", "50.00", 2))),
                         Decimal("100.00"))

    def test_regular_shipping_just_below_100(self):
        self.assertEqual(order_total(order("regular", ("A1", "99.99", 1))),
                         Decimal("104.99"))

    def test_regular_free_shipping_above_100(self):
        self.assertEqual(order_total(order("regular", ("A1", "150.00", 1))),
                         Decimal("150.00"))

    def test_member_gets_ten_percent_off_and_free_shipping(self):
        self.assertEqual(order_total(order("member", ("A1", "12.50", 2))),
                         Decimal("22.50"))

    def test_member_above_threshold(self):
        self.assertEqual(order_total(order("member", ("A1", "200.00", 1))),
                         Decimal("180.00"))

    def test_member_discount_rounds_half_up(self):
        # 10% of 0.05 is 0.005 -> 0.01 with ROUND_HALF_UP
        # (banker's rounding would give 0.00).
        self.assertEqual(order_total(order("member", ("A1", "0.05", 1))),
                         Decimal("0.04"))

    def test_member_discount_rounds_down_below_half(self):
        # 10% of 0.14 is 0.014 -> 0.01
        self.assertEqual(order_total(order("member", ("A1", "0.14", 1))),
                         Decimal("0.13"))

    def test_member_discount_half_cent_on_larger_amount(self):
        # 10% of 12.25 is 1.225 -> 1.23; 12.25 - 1.23 = 11.02
        self.assertEqual(order_total(order("member", ("A1", "12.25", 1))),
                         Decimal("11.02"))

    def test_no_float_errors(self):
        # 0.10 * 3 + 0.20 * 3 is exactly 0.90 with Decimal.
        o = order("regular", ("A1", "0.10", 3), ("B2", "0.20", 3))
        self.assertEqual(order_total(o), Decimal("5.90"))

    def test_line_amount_rounded_half_up(self):
        # 0.125 * 1 -> 0.13
        self.assertEqual(order_total(order("regular", ("A1", "0.125", 1))),
                         Decimal("5.13"))

    def test_empty_order_regular_pays_shipping(self):
        self.assertEqual(order_total(order("regular")), Decimal("5.00"))

    def test_empty_order_member(self):
        self.assertEqual(order_total(order("member")), Decimal("0.00"))

    def test_unknown_customer_raises(self):
        with self.assertRaises(ValueError):
            order_total(order("vip", ("A1", "12.50", 2)))

    def test_customer_type_is_case_sensitive(self):
        with self.assertRaises(ValueError):
            order_total(order("Member", ("A1", "12.50", 2)))

    def test_missing_customer_raises(self):
        o = order("regular", ("A1", "1.00", 1))
        del o["customer"]
        with self.assertRaises(ValueError):
            order_total(o)

    def test_does_not_mutate_order(self):
        o = order("member", ("A1", "12.50", 2))
        snapshot = order("member", ("A1", "12.50", 2))
        order_total(o)
        receipt_lines(o)
        self.assertEqual(o, snapshot)


class ReceiptLinesTests(unittest.TestCase):
    def test_spec_example(self):
        self.assertEqual(receipt_lines(order("regular", ("A1", "12.50", 2))), [
            "A1 x 2 @ 12.50 = 25.00",
            "Subtotal: 25.00",
            "Discount: 0.00",
            "Shipping: 5.00",
            "Total: 30.00",
        ])

    def test_member_multiple_lines(self):
        o = order("member", ("A1", "12.50", 2), ("B2", "3.25", 4))
        self.assertEqual(receipt_lines(o), [
            "A1 x 2 @ 12.50 = 25.00",
            "B2 x 4 @ 3.25 = 13.00",
            "Subtotal: 38.00",
            "Discount: 3.80",
            "Shipping: 0.00",
            "Total: 34.20",
        ])

    def test_amounts_padded_to_two_decimals(self):
        o = order("regular", ("X9", "5", 3), ("Y8", "2.5", 1))
        self.assertEqual(receipt_lines(o), [
            "X9 x 3 @ 5.00 = 15.00",
            "Y8 x 1 @ 2.50 = 2.50",
            "Subtotal: 17.50",
            "Discount: 0.00",
            "Shipping: 5.00",
            "Total: 22.50",
        ])

    def test_member_discount_half_up_on_receipt(self):
        self.assertEqual(receipt_lines(order("member", ("A1", "0.05", 1))), [
            "A1 x 1 @ 0.05 = 0.05",
            "Subtotal: 0.05",
            "Discount: 0.01",
            "Shipping: 0.00",
            "Total: 0.04",
        ])

    def test_regular_free_shipping(self):
        lines = receipt_lines(order("regular", ("A1", "100.00", 1)))
        self.assertEqual(lines[-2:], ["Shipping: 0.00", "Total: 100.00"])

    def test_empty_order_has_only_summary(self):
        self.assertEqual(receipt_lines(order("regular")), [
            "Subtotal: 0.00",
            "Discount: 0.00",
            "Shipping: 5.00",
            "Total: 5.00",
        ])

    def test_total_line_matches_order_total(self):
        o = order("member", ("A1", "0.05", 1), ("B2", "19.99", 3))
        self.assertEqual(receipt_lines(o)[-1], "Total: " + str(order_total(o)))

    def test_unknown_customer_raises(self):
        with self.assertRaises(ValueError):
            receipt_lines(order("guest", ("A1", "12.50", 2)))


if __name__ == "__main__":
    unittest.main()
