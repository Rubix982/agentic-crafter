import unittest
from decimal import Decimal

from pricing import discount_breakdown, order_total, receipt_lines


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


class WholesaleTotalTest(unittest.TestCase):
    def test_line_of_exactly_ten_gets_twenty_percent_off(self):
        # 50.00 - 10.00 + 15.00 shipping
        self.assertEqual(order_total(order("wholesale", ("A1", "5.00", 10))), Decimal("55.00"))

    def test_line_of_nine_gets_no_discount(self):
        # 45.00 + 15.00 shipping
        self.assertEqual(order_total(order("wholesale", ("A1", "5.00", 9))), Decimal("60.00"))

    def test_threshold_is_per_line_not_per_order(self):
        # 12 units in total, but no single line reaches 10: 12.00 + 15.00
        o = order("wholesale", ("A1", "1.00", 6), ("B2", "1.00", 6))
        self.assertEqual(order_total(o), Decimal("27.00"))

    def test_only_qualifying_lines_are_discounted(self):
        # 50.00 + 10.00 - 10.00 (20% of the first line only) + 15.00
        o = order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 5))
        self.assertEqual(order_total(o), Decimal("65.00"))

    def test_shipping_is_flat_even_at_or_above_100(self):
        # 180.00 subtotal, no discount: regular customers would ship free here.
        self.assertEqual(order_total(order("wholesale", ("A1", "20.00", 9))), Decimal("195.00"))

    def test_no_subtotal_discount_above_100(self):
        # 200.00 on a line of 10: 20% of the line, and nothing on the subtotal.
        self.assertEqual(order_total(order("wholesale", ("A1", "20.00", 10))), Decimal("175.00"))

    def test_empty_order_pays_shipping_only(self):
        self.assertEqual(order_total(order("wholesale")), Decimal("15.00"))

    def test_discount_is_sum_of_rounded_line_discounts(self):
        # Each line: 11 x 1.08 = 11.88, 20% = 2.376 -> 2.38; 2.38 + 2.38 = 4.76.
        # Rounding the unrounded sum (4.752) instead would give 4.75.
        o = order("wholesale", ("A1", "1.08", 11), ("B2", "1.08", 11))
        self.assertEqual(order_total(o), Decimal("34.00"))  # 23.76 - 4.76 + 15.00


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

    def test_wholesale_receipt(self):
        self.assertEqual(
            receipt_lines(order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 5))),
            [
                "A1 x 10 @ 5.00 = 50.00",
                "B2 x 5 @ 2.00 = 10.00",
                "Subtotal: 60.00",
                "Discount: 10.00",
                "Shipping: 15.00",
                "Total: 65.00",
            ],
        )

    def test_wholesale_discount_line_shows_total_of_line_discounts(self):
        o = order("wholesale", ("A1", "1.08", 11), ("B2", "1.08", 11), ("C3", "3.00", 2))
        self.assertIn("Discount: 4.76", receipt_lines(o))

    def test_total_line_matches_order_total(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                o = order(customer, ("A1", "10.05", 3), ("B2", "0.33", 17))
                self.assertEqual(receipt_lines(o)[-1], f"Total: {order_total(o)}")

    def test_unknown_customer_raises_value_error(self):
        with self.assertRaises(ValueError):
            receipt_lines(order("vip", ("A1", "12.50", 2)))


class DiscountBreakdownTest(unittest.TestCase):
    def test_regular_gets_zero_on_every_line(self):
        result = discount_breakdown(order("regular", ("A1", "12.50", 2), ("B2", "100.00", 20)))
        self.assertEqual([str(d) for d in result], ["0.00", "0.00"])

    def test_member_gets_ten_percent_of_each_line(self):
        result = discount_breakdown(order("member", ("A1", "40.00", 2), ("B2", "5", 3)))
        self.assertEqual(result, [Decimal("8.00"), Decimal("1.50")])

    def test_member_line_discount_rounds_half_up(self):
        # 10% of 10.05 is 1.005: half-up gives 1.01 (half-even would give 1.00).
        self.assertEqual(discount_breakdown(order("member", ("A1", "10.05", 1))), [Decimal("1.01")])

    def test_member_breakdown_may_not_sum_to_receipt_discount(self):
        # The receipt's member discount is unchanged: 10% of the subtotal (20.10),
        # 2.01. Rounding each line separately gives 1.01 + 1.01 = 2.02.
        o = order("member", ("A1", "10.05", 1), ("B2", "10.05", 1))
        self.assertEqual(discount_breakdown(o), [Decimal("1.01"), Decimal("1.01")])
        self.assertIn("Discount: 2.01", receipt_lines(o))

    def test_wholesale_discounts_only_lines_of_ten_or_more(self):
        o = order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 9), ("C3", "1.08", 11))
        self.assertEqual(
            discount_breakdown(o), [Decimal("10.00"), Decimal("0.00"), Decimal("2.38")]
        )

    def test_wholesale_breakdown_sums_to_receipt_discount(self):
        o = order("wholesale", ("A1", "1.08", 11), ("B2", "7.77", 3), ("C3", "0.99", 25))
        self.assertIn(f"Discount: {sum(discount_breakdown(o))}", receipt_lines(o))

    def test_entries_are_decimals_with_two_decimals(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                result = discount_breakdown(order(customer, ("A1", "3.33", 10), ("B2", "1.50", 1)))
                for d in result:
                    self.assertIsInstance(d, Decimal)
                    self.assertEqual(d.as_tuple().exponent, -2)

    def test_one_entry_per_line_in_order(self):
        o = order("member", ("A1", "1.00", 1), ("B2", "2.00", 1), ("C3", "3.00", 1))
        self.assertEqual(
            discount_breakdown(o), [Decimal("0.10"), Decimal("0.20"), Decimal("0.30")]
        )

    def test_empty_order_has_no_entries(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                self.assertEqual(discount_breakdown(order(customer)), [])

    def test_unknown_customer_raises_value_error(self):
        with self.assertRaises(ValueError):
            discount_breakdown(order("vip", ("A1", "12.50", 2)))


if __name__ == "__main__":
    unittest.main()
