import copy
import unittest
from decimal import Decimal

from pricing import discount_breakdown, order_total, receipt_lines


def make_order(customer, *lines):
    """Build an order from (sku, unit_price, qty) tuples."""
    return {
        "customer": customer,
        "lines": [
            {"sku": sku, "unit_price": price, "qty": qty}
            for sku, price, qty in lines
        ],
    }


class OrderTotalRegularTests(unittest.TestCase):
    def test_spec_example(self):
        order = make_order("regular", ("A1", "12.50", 2))
        self.assertEqual(order_total(order), Decimal("30.00"))

    def test_returns_decimal_with_two_places(self):
        total = order_total(make_order("regular", ("A1", "12.50", 2)))
        self.assertIsInstance(total, Decimal)
        self.assertEqual(str(total), "30.00")

    def test_sums_multiple_lines(self):
        order = make_order(
            "regular", ("A1", "12.50", 2), ("B2", "3.25", 4), ("C3", "0.99", 1)
        )
        # 25.00 + 13.00 + 0.99 = 38.99, plus 5.00 shipping
        self.assertEqual(order_total(order), Decimal("43.99"))

    def test_no_discount_for_regular(self):
        order = make_order("regular", ("A1", "150.00", 1))
        self.assertEqual(order_total(order), Decimal("150.00"))

    def test_shipping_charged_just_below_threshold(self):
        order = make_order("regular", ("A1", "99.99", 1))
        self.assertEqual(order_total(order), Decimal("104.99"))

    def test_free_shipping_at_exactly_threshold(self):
        order = make_order("regular", ("A1", "100.00", 1))
        self.assertEqual(order_total(order), Decimal("100.00"))

    def test_free_shipping_threshold_uses_whole_subtotal(self):
        order = make_order("regular", ("A1", "60.00", 1), ("B2", "40.00", 1))
        self.assertEqual(order_total(order), Decimal("100.00"))

    def test_free_shipping_above_threshold(self):
        order = make_order("regular", ("A1", "50.00", 3))
        self.assertEqual(order_total(order), Decimal("150.00"))

    def test_empty_order_still_pays_shipping(self):
        self.assertEqual(order_total(make_order("regular")), Decimal("5.00"))

    def test_decimal_arithmetic_is_exact(self):
        # 0.10 * 3 would be 0.30000000000000004 with floats.
        order = make_order("regular", ("A1", "0.10", 3))
        self.assertEqual(order_total(order), Decimal("5.30"))


class OrderTotalMemberTests(unittest.TestCase):
    def test_ten_percent_discount_and_free_shipping(self):
        order = make_order("member", ("A1", "12.50", 2))
        # 25.00 - 2.50 + 0.00
        self.assertEqual(order_total(order), Decimal("22.50"))

    def test_discount_above_threshold(self):
        order = make_order("member", ("A1", "100.00", 2))
        self.assertEqual(order_total(order), Decimal("180.00"))

    def test_discount_rounds_half_up(self):
        # 10% of 25.05 = 2.505 -> 2.51 (half-even would give 2.50)
        order = make_order("member", ("A1", "25.05", 1))
        self.assertEqual(order_total(order), Decimal("22.54"))

    def test_discount_rounds_half_up_on_small_amount(self):
        # 10% of 0.05 = 0.005 -> 0.01 (half-even would give 0.00)
        order = make_order("member", ("A1", "0.05", 1))
        self.assertEqual(order_total(order), Decimal("0.04"))

    def test_total_is_rounded_to_cents(self):
        order = make_order("member", ("A1", "33.33", 1))
        # discount 3.333 -> 3.33, total 30.00
        total = order_total(order)
        self.assertEqual(total, Decimal("30.00"))
        self.assertEqual(total.as_tuple().exponent, -2)

    def test_empty_order_is_free(self):
        self.assertEqual(order_total(make_order("member")), Decimal("0.00"))


class OrderTotalWholesaleTests(unittest.TestCase):
    def test_qty_ten_gets_twenty_percent_off(self):
        # 25.00 - 5.00 + 15.00
        order = make_order("wholesale", ("A1", "2.50", 10))
        self.assertEqual(order_total(order), Decimal("35.00"))

    def test_qty_nine_gets_no_discount(self):
        # 22.50 - 0.00 + 15.00
        order = make_order("wholesale", ("A1", "2.50", 9))
        self.assertEqual(order_total(order), Decimal("37.50"))

    def test_discount_is_per_line_not_per_order(self):
        # Total qty is 15, but no single line reaches 10.
        order = make_order("wholesale", ("A1", "2.00", 5), ("B2", "2.00", 5),
                           ("C3", "2.00", 5))
        self.assertEqual(order_total(order), Decimal("45.00"))

    def test_mixed_lines(self):
        order = make_order(
            "wholesale", ("A1", "2.50", 10), ("B2", "4.00", 3), ("C3", "1.99", 12)
        )
        # amounts 25.00 + 12.00 + 23.88 = 60.88
        # discounts 5.00 + 0.00 + 4.78 (4.776) = 9.78
        # 60.88 - 9.78 + 15.00
        self.assertEqual(order_total(order), Decimal("66.10"))

    def test_discount_is_sum_of_rounded_line_discounts(self):
        # Each line: 17 x 0.59 = 10.03, 20% = 2.006 -> 2.01.
        # Line discounts total 4.02; 20% of 20.06 would be 4.01.
        order = make_order("wholesale", ("A1", "0.59", 17), ("B2", "0.59", 17))
        self.assertEqual(order_total(order), Decimal("31.04"))

    def test_flat_shipping_below_regular_threshold(self):
        order = make_order("wholesale", ("A1", "1.00", 1))
        self.assertEqual(order_total(order), Decimal("16.00"))

    def test_flat_shipping_at_and_above_regular_threshold(self):
        # No free shipping at 100.00 or more, unlike regular customers.
        cases = [
            (make_order("wholesale", ("A1", "100.00", 1)), Decimal("115.00")),
            (make_order("wholesale", ("A1", "120.00", 1)), Decimal("135.00")),
            # 500.00 - 100.00 + 15.00
            (make_order("wholesale", ("A1", "50.00", 10)), Decimal("415.00")),
        ]
        for order, expected in cases:
            with self.subTest(order=order):
                self.assertEqual(order_total(order), expected)

    def test_no_member_style_subtotal_discount(self):
        order = make_order("wholesale", ("A1", "200.00", 1))
        self.assertEqual(order_total(order), Decimal("215.00"))

    def test_empty_order_pays_flat_shipping(self):
        self.assertEqual(order_total(make_order("wholesale")), Decimal("15.00"))

    def test_total_is_rounded_to_cents(self):
        total = order_total(make_order("wholesale", ("A1", "1.99", 12)))
        # 23.88 - 4.78 + 15.00
        self.assertEqual(total, Decimal("34.10"))
        self.assertEqual(total.as_tuple().exponent, -2)


class DiscountBreakdownTests(unittest.TestCase):
    def test_regular_entries_are_all_zero(self):
        order = make_order("regular", ("A1", "12.50", 2), ("B2", "150.00", 20))
        result = discount_breakdown(order)
        self.assertEqual(result, [Decimal("0.00"), Decimal("0.00")])
        self.assertEqual([str(d) for d in result], ["0.00", "0.00"])

    def test_member_entries_are_ten_percent_of_each_line(self):
        order = make_order("member", ("A1", "12.50", 2), ("B2", "3.25", 4))
        self.assertEqual(
            discount_breakdown(order), [Decimal("2.50"), Decimal("1.30")]
        )

    def test_member_entries_round_half_up(self):
        # 2.505 -> 2.51 and 0.005 -> 0.01 (half-even: 2.50 and 0.00)
        order = make_order("member", ("A1", "25.05", 1), ("B2", "0.05", 1))
        self.assertEqual(
            discount_breakdown(order), [Decimal("2.51"), Decimal("0.01")]
        )

    def test_wholesale_entries(self):
        order = make_order(
            "wholesale", ("A1", "2.50", 10), ("B2", "4.00", 3), ("C3", "1.99", 12)
        )
        self.assertEqual(
            discount_breakdown(order),
            [Decimal("5.00"), Decimal("0.00"), Decimal("4.78")],
        )

    def test_wholesale_qty_threshold_boundary(self):
        order = make_order("wholesale", ("A1", "1.00", 9), ("B2", "1.00", 10))
        self.assertEqual(
            discount_breakdown(order), [Decimal("0.00"), Decimal("2.00")]
        )

    def test_entries_follow_line_order(self):
        lines = [("A1", "2.50", 10), ("B2", "4.00", 3), ("C3", "1.99", 12)]
        forward = discount_breakdown(make_order("wholesale", *lines))
        backward = discount_breakdown(make_order("wholesale", *reversed(lines)))
        self.assertEqual(backward, list(reversed(forward)))

    def test_one_entry_per_line_including_duplicate_skus(self):
        order = make_order("member", ("A1", "10.00", 1), ("A1", "10.00", 1))
        self.assertEqual(
            discount_breakdown(order), [Decimal("1.00"), Decimal("1.00")]
        )

    def test_empty_order_gives_empty_list(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                self.assertEqual(discount_breakdown(make_order(customer)), [])

    def test_entries_are_decimals_with_two_places(self):
        orders = [
            make_order("regular", ("A1", "7", 3)),
            make_order("member", ("A1", "7", 3)),
            make_order("wholesale", ("A1", "7", 30), ("B2", "7", 3)),
        ]
        for order in orders:
            for entry in discount_breakdown(order):
                with self.subTest(order=order, entry=entry):
                    self.assertIsInstance(entry, Decimal)
                    self.assertEqual(entry.as_tuple().exponent, -2)

    def test_wholesale_entries_sum_to_receipt_discount(self):
        orders = [
            make_order("wholesale", ("A1", "2.50", 10), ("B2", "4.00", 3),
                       ("C3", "1.99", 12)),
            make_order("wholesale", ("A1", "0.59", 17), ("B2", "0.59", 17)),
            make_order("wholesale", ("A1", "3.00", 2)),
        ]
        for order in orders:
            with self.subTest(order=order):
                total = sum(discount_breakdown(order), Decimal("0.00"))
                self.assertIn(f"Discount: {total}", receipt_lines(order))

    def test_member_entries_may_not_sum_to_receipt_discount(self):
        # The member order discount is still 10% of the subtotal, rounded
        # once (SPEC.md), while each breakdown entry is rounded on its own
        # line (CHANGE.md). Here the two disagree by a cent: the entries are
        # 0.01 + 0.01 = 0.02, but 10% of the 0.10 subtotal is 0.01.
        order = make_order("member", ("A1", "0.05", 1), ("B2", "0.05", 1))
        self.assertEqual(
            discount_breakdown(order), [Decimal("0.01"), Decimal("0.01")]
        )
        self.assertIn("Discount: 0.01", receipt_lines(order))
        self.assertEqual(order_total(order), Decimal("0.09"))

    def test_does_not_mutate_order(self):
        order = make_order("wholesale", ("A1", "2.50", 10))
        snapshot = copy.deepcopy(order)
        discount_breakdown(order)
        self.assertEqual(order, snapshot)


class LineRoundingTests(unittest.TestCase):
    def test_line_amount_rounds_half_up(self):
        # 0.125 -> 0.13 (half-even would give 0.12)
        order = make_order("regular", ("A1", "0.125", 1))
        self.assertEqual(order_total(order), Decimal("5.13"))

    def test_unit_price_without_cents(self):
        order = make_order("regular", ("A1", "7", 3))
        self.assertEqual(order_total(order), Decimal("26.00"))


class UnknownCustomerTests(unittest.TestCase):
    def test_order_total_rejects_unknown_customer(self):
        with self.assertRaises(ValueError):
            order_total(make_order("vip", ("A1", "10.00", 1)))

    def test_receipt_lines_rejects_unknown_customer(self):
        with self.assertRaises(ValueError):
            receipt_lines(make_order("vip", ("A1", "10.00", 1)))

    def test_discount_breakdown_rejects_unknown_customer(self):
        with self.assertRaises(ValueError):
            discount_breakdown(make_order("vip", ("A1", "10.00", 1)))

    def test_customer_type_is_case_sensitive(self):
        with self.assertRaises(ValueError):
            order_total(make_order("Member", ("A1", "10.00", 1)))

    def test_wholesale_customer_type_is_case_sensitive(self):
        with self.assertRaises(ValueError):
            order_total(make_order("Wholesale", ("A1", "10.00", 10)))

    def test_missing_customer_is_rejected(self):
        with self.assertRaises(ValueError):
            order_total({"lines": [{"sku": "A1", "unit_price": "1.00", "qty": 1}]})

    def test_none_customer_is_rejected(self):
        with self.assertRaises(ValueError):
            order_total(make_order(None, ("A1", "10.00", 1)))


class ReceiptLinesTests(unittest.TestCase):
    def test_spec_example(self):
        order = make_order("regular", ("A1", "12.50", 2))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 2 @ 12.50 = 25.00",
                "Subtotal: 25.00",
                "Discount: 0.00",
                "Shipping: 5.00",
                "Total: 30.00",
            ],
        )

    def test_member_with_multiple_lines(self):
        order = make_order("member", ("A1", "12.50", 2), ("B2", "3.25", 4))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 2 @ 12.50 = 25.00",
                "B2 x 4 @ 3.25 = 13.00",
                "Subtotal: 38.00",
                "Discount: 3.80",
                "Shipping: 0.00",
                "Total: 34.20",
            ],
        )

    def test_regular_free_shipping(self):
        order = make_order("regular", ("Z9", "50.00", 2))
        self.assertEqual(
            receipt_lines(order),
            [
                "Z9 x 2 @ 50.00 = 100.00",
                "Subtotal: 100.00",
                "Discount: 0.00",
                "Shipping: 0.00",
                "Total: 100.00",
            ],
        )

    def test_amounts_padded_to_two_decimals(self):
        order = make_order("regular", ("A1", "12.5", 2), ("B2", "3", 1))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 2 @ 12.50 = 25.00",
                "B2 x 1 @ 3.00 = 3.00",
                "Subtotal: 28.00",
                "Discount: 0.00",
                "Shipping: 5.00",
                "Total: 33.00",
            ],
        )

    def test_rounded_discount_shown_and_used_in_total(self):
        order = make_order("member", ("A1", "25.05", 1))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 1 @ 25.05 = 25.05",
                "Subtotal: 25.05",
                "Discount: 2.51",
                "Shipping: 0.00",
                "Total: 22.54",
            ],
        )

    def test_wholesale_discount_line_is_total_of_line_discounts(self):
        order = make_order(
            "wholesale", ("A1", "2.50", 10), ("B2", "4.00", 3), ("C3", "1.99", 12)
        )
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 10 @ 2.50 = 25.00",
                "B2 x 3 @ 4.00 = 12.00",
                "C3 x 12 @ 1.99 = 23.88",
                "Subtotal: 60.88",
                "Discount: 9.78",
                "Shipping: 15.00",
                "Total: 66.10",
            ],
        )

    def test_wholesale_without_qualifying_lines(self):
        order = make_order("wholesale", ("A1", "120.00", 1))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 1 @ 120.00 = 120.00",
                "Subtotal: 120.00",
                "Discount: 0.00",
                "Shipping: 15.00",
                "Total: 135.00",
            ],
        )

    def test_wholesale_empty_order(self):
        self.assertEqual(
            receipt_lines(make_order("wholesale")),
            [
                "Subtotal: 0.00",
                "Discount: 0.00",
                "Shipping: 15.00",
                "Total: 15.00",
            ],
        )

    def test_empty_order_has_only_summary_lines(self):
        self.assertEqual(
            receipt_lines(make_order("regular")),
            [
                "Subtotal: 0.00",
                "Discount: 0.00",
                "Shipping: 5.00",
                "Total: 5.00",
            ],
        )

    def test_receipt_total_matches_order_total(self):
        orders = [
            make_order("regular", ("A1", "12.50", 2)),
            make_order("regular", ("A1", "99.99", 1), ("B2", "0.01", 1)),
            make_order("member", ("A1", "33.33", 3), ("B2", "0.125", 7)),
            make_order("wholesale", ("A1", "0.59", 17), ("B2", "0.125", 70)),
        ]
        for order in orders:
            with self.subTest(order=order):
                self.assertEqual(
                    receipt_lines(order)[-1], "Total: " + str(order_total(order))
                )

    def test_does_not_mutate_order(self):
        order = make_order("member", ("A1", "12.50", 2))
        snapshot = copy.deepcopy(order)
        receipt_lines(order)
        order_total(order)
        self.assertEqual(order, snapshot)


if __name__ == "__main__":
    unittest.main()
