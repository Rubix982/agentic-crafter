import unittest
from decimal import Decimal

from pricing import discount_breakdown, order_total, receipt_lines


def order(customer, *lines):
    return {
        "customer": customer,
        "lines": [
            {"sku": sku, "unit_price": price, "qty": qty}
            for sku, price, qty in lines
        ],
    }


def decimals(*values):
    return [Decimal(v) for v in values]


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
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                o = order(customer, ("A1", "12.50", 2), ("B2", "1.00", 10))
                snapshot = order(customer, ("A1", "12.50", 2),
                                 ("B2", "1.00", 10))
                order_total(o)
                receipt_lines(o)
                discount_breakdown(o)
                self.assertEqual(o, snapshot)

    # --- wholesale (CHANGE.md) ---

    def test_wholesale_qty_10_gets_20_percent_off_line(self):
        # 50.00 - 10.00 discount + 15.00 shipping
        self.assertEqual(order_total(order("wholesale", ("A1", "5.00", 10))),
                         Decimal("55.00"))

    def test_wholesale_qty_9_gets_no_discount(self):
        # 45.00 + 15.00 shipping
        self.assertEqual(order_total(order("wholesale", ("A1", "5.00", 9))),
                         Decimal("60.00"))

    def test_wholesale_mixed_lines(self):
        o = order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 9),
                  ("C3", "1.50", 12))
        # subtotal 50.00 + 18.00 + 18.00 = 86.00
        # discount 10.00 + 0.00 + 3.60 = 13.60; + 15.00 shipping
        self.assertEqual(order_total(o), Decimal("87.40"))

    def test_wholesale_shipping_flat_even_above_100(self):
        # 200.00 - 40.00 + 15.00: no free shipping for wholesale.
        self.assertEqual(order_total(order("wholesale", ("A1", "10.00", 20))),
                         Decimal("175.00"))

    def test_wholesale_shipping_flat_below_100(self):
        self.assertEqual(order_total(order("wholesale", ("A1", "1.00", 1))),
                         Decimal("16.00"))

    def test_empty_order_wholesale_pays_flat_shipping(self):
        self.assertEqual(order_total(order("wholesale")), Decimal("15.00"))

    def test_wholesale_qty_threshold_is_per_line_not_per_sku(self):
        # Two lines of the same SKU, 5 each: neither line reaches 10.
        o = order("wholesale", ("A1", "1.00", 5), ("A1", "1.00", 5))
        self.assertEqual(order_total(o), Decimal("25.00"))

    def test_wholesale_line_discount_rounds_up(self):
        # 0.13 line; 20% is 0.026 -> 0.03; 0.13 - 0.03 + 15.00
        self.assertEqual(order_total(order("wholesale", ("A1", "0.01", 13))),
                         Decimal("15.10"))

    def test_wholesale_line_discount_rounds_down(self):
        # 0.11 line; 20% is 0.022 -> 0.02; 0.11 - 0.02 + 15.00
        self.assertEqual(order_total(order("wholesale", ("A1", "0.01", 11))),
                         Decimal("15.09"))

    def test_wholesale_discount_is_sum_of_rounded_line_discounts(self):
        # Each line: 0.13 -> 0.03 off, so 0.06 total. Taking 20% of the
        # 0.26 subtotal would give 0.05 instead.
        o = order("wholesale", ("A1", "0.01", 13), ("B2", "0.01", 13))
        self.assertEqual(order_total(o), Decimal("15.20"))

    def test_large_qty_gives_no_extra_discount_to_regular_or_member(self):
        # The qty >= 10 rule is wholesale-only.
        self.assertEqual(order_total(order("regular", ("A1", "5.00", 10))),
                         Decimal("55.00"))
        self.assertEqual(order_total(order("member", ("A1", "5.00", 10))),
                         Decimal("45.00"))

    def test_wholesale_customer_type_is_case_sensitive(self):
        with self.assertRaises(ValueError):
            order_total(order("Wholesale", ("A1", "5.00", 10)))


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

    def test_wholesale_receipt(self):
        o = order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 9))
        self.assertEqual(receipt_lines(o), [
            "A1 x 10 @ 5.00 = 50.00",
            "B2 x 9 @ 2.00 = 18.00",
            "Subtotal: 68.00",
            "Discount: 10.00",
            "Shipping: 15.00",
            "Total: 73.00",
        ])

    def test_wholesale_receipt_without_discount(self):
        lines = receipt_lines(order("wholesale", ("A1", "200.00", 1)))
        self.assertEqual(lines[-3:], [
            "Discount: 0.00",
            "Shipping: 15.00",
            "Total: 215.00",
        ])

    def test_wholesale_empty_order_has_only_summary(self):
        self.assertEqual(receipt_lines(order("wholesale")), [
            "Subtotal: 0.00",
            "Discount: 0.00",
            "Shipping: 15.00",
            "Total: 15.00",
        ])

    def test_wholesale_total_line_matches_order_total(self):
        o = order("wholesale", ("A1", "0.01", 13), ("B2", "19.99", 30))
        self.assertEqual(receipt_lines(o)[-1], "Total: " + str(order_total(o)))


class DiscountBreakdownTests(unittest.TestCase):
    def test_regular_every_entry_is_zero(self):
        o = order("regular", ("A1", "12.50", 2), ("B2", "3.25", 40))
        result = discount_breakdown(o)
        self.assertEqual(result, decimals("0.00", "0.00"))
        self.assertEqual([str(d) for d in result], ["0.00", "0.00"])

    def test_member_ten_percent_of_each_line(self):
        o = order("member", ("A1", "12.50", 2), ("B2", "3.25", 4))
        # 10% of 25.00 and of 13.00
        self.assertEqual(discount_breakdown(o), decimals("2.50", "1.30"))

    def test_member_qty_10_still_ten_percent(self):
        self.assertEqual(discount_breakdown(order("member", ("A1", "5.00", 10))),
                         decimals("5.00"))

    def test_member_entries_round_half_up(self):
        o = order("member", ("A1", "0.05", 1), ("B2", "0.14", 1),
                  ("C3", "12.25", 1))
        # 0.005 -> 0.01, 0.014 -> 0.01, 1.225 -> 1.23
        self.assertEqual(discount_breakdown(o),
                         decimals("0.01", "0.01", "1.23"))

    def test_member_entries_are_per_line_but_receipt_discount_is_on_subtotal(self):
        # CHANGE.md defines member breakdown entries per line, while the
        # SPEC.md member discount (unchanged) is 10% of the subtotal. With
        # per-line rounding the two can differ: here 0.01 + 0.01 per line
        # vs 10% of 0.10 = 0.01 on the receipt.
        o = order("member", ("A1", "0.05", 1), ("B2", "0.05", 1))
        self.assertEqual(discount_breakdown(o), decimals("0.01", "0.01"))
        self.assertIn("Discount: 0.01", receipt_lines(o))

    def test_wholesale_entries_follow_line_order(self):
        o = order("wholesale", ("A1", "5.00", 10), ("B2", "2.00", 9),
                  ("C3", "1.50", 12))
        self.assertEqual(discount_breakdown(o),
                         decimals("10.00", "0.00", "3.60"))

    def test_wholesale_threshold_boundary(self):
        o = order("wholesale", ("A1", "1.00", 9), ("B2", "1.00", 10),
                  ("C3", "1.00", 11))
        self.assertEqual(discount_breakdown(o),
                         decimals("0.00", "2.00", "2.20"))

    def test_wholesale_entries_round_half_up_to_cents(self):
        o = order("wholesale", ("A1", "0.01", 13), ("B2", "0.01", 11))
        # 0.026 -> 0.03, 0.022 -> 0.02
        self.assertEqual(discount_breakdown(o), decimals("0.03", "0.02"))

    def test_wholesale_entries_sum_to_receipt_discount(self):
        o = order("wholesale", ("A1", "0.01", 13), ("B2", "0.01", 13),
                  ("C3", "19.99", 30), ("D4", "7.77", 3))
        total_discount = sum(discount_breakdown(o), Decimal("0"))
        self.assertIn(f"Discount: {total_discount}", receipt_lines(o))

    def test_entries_are_decimals_with_cents(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                o = order(customer, ("A1", "5", 10), ("B2", "2.5", 1))
                for entry in discount_breakdown(o):
                    self.assertIsInstance(entry, Decimal)
                    self.assertEqual(entry.as_tuple().exponent, -2)

    def test_one_entry_per_line(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                o = order(customer, ("A1", "1.00", 1), ("B2", "1.00", 10),
                          ("C3", "1.00", 100))
                self.assertEqual(len(discount_breakdown(o)), 3)

    def test_empty_order_gives_empty_list(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                self.assertEqual(discount_breakdown(order(customer)), [])

    def test_unknown_customer_raises(self):
        with self.assertRaises(ValueError):
            discount_breakdown(order("vip", ("A1", "12.50", 2)))

    def test_missing_customer_raises(self):
        o = order("regular", ("A1", "1.00", 1))
        del o["customer"]
        with self.assertRaises(ValueError):
            discount_breakdown(o)

    def test_unknown_customer_raises_even_for_empty_order(self):
        with self.assertRaises(ValueError):
            discount_breakdown(order("guest"))


if __name__ == "__main__":
    unittest.main()
