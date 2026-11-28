import copy
import unittest
from decimal import Decimal

from pricing import discount_breakdown, order_total, receipt_lines


def make_order(customer, *lines):
    """Build an order dict from (sku, unit_price, qty) tuples."""
    return {
        "customer": customer,
        "lines": [{"sku": sku, "unit_price": price, "qty": qty} for sku, price, qty in lines],
    }


class OrderTotalTest(unittest.TestCase):
    def test_regular_customer_below_threshold_pays_shipping(self):
        order = make_order("regular", ("A1", "12.50", 2))
        self.assertEqual(order_total(order), Decimal("30.00"))

    def test_total_is_a_decimal_in_cents(self):
        total = order_total(make_order("regular", ("A1", "12.50", 2)))
        self.assertIsInstance(total, Decimal)
        self.assertEqual(str(total), "30.00")

    def test_subtotal_sums_every_line(self):
        order = make_order("regular", ("A1", "12.50", 2), ("B2", "3.10", 3))
        self.assertEqual(order_total(order), Decimal("39.30"))  # 25.00 + 9.30 + 5.00

    def test_regular_subtotal_of_exactly_100_ships_free(self):
        order = make_order("regular", ("A1", "50.00", 2))
        self.assertEqual(order_total(order), Decimal("100.00"))

    def test_regular_subtotal_just_below_100_pays_shipping(self):
        order = make_order("regular", ("A1", "99.99", 1))
        self.assertEqual(order_total(order), Decimal("104.99"))

    def test_regular_customer_gets_no_discount(self):
        order = make_order("regular", ("A1", "200.00", 1))
        self.assertEqual(order_total(order), Decimal("200.00"))

    def test_member_gets_ten_percent_off_and_free_shipping(self):
        order = make_order("member", ("A1", "12.50", 2))
        self.assertEqual(order_total(order), Decimal("22.50"))

    def test_member_above_threshold(self):
        order = make_order("member", ("A1", "60.00", 2))
        self.assertEqual(order_total(order), Decimal("108.00"))

    def test_member_discount_rounds_half_up(self):
        # 10% of 25.05 is 2.505: half-up gives 2.51 (half-even would give 2.50).
        order = make_order("member", ("A1", "25.05", 1))
        self.assertEqual(order_total(order), Decimal("22.54"))

    def test_line_amount_rounds_half_up(self):
        # 0.125 rounds to 0.13 half-up (half-even would give 0.12).
        order = make_order("regular", ("A1", "0.125", 1))
        self.assertEqual(order_total(order), Decimal("5.13"))

    def test_wholesale_line_of_qty_10_gets_twenty_percent_off(self):
        order = make_order("wholesale", ("A1", "10.00", 10))
        self.assertEqual(order_total(order), Decimal("95.00"))  # 100.00 - 20.00 + 15.00

    def test_wholesale_line_of_qty_9_gets_no_discount(self):
        order = make_order("wholesale", ("A1", "10.00", 9))
        self.assertEqual(order_total(order), Decimal("105.00"))  # 90.00 - 0.00 + 15.00

    def test_wholesale_discount_is_per_line_not_on_the_subtotal(self):
        # Only the qty-10 line is discounted; no other discount applies, even though
        # the subtotal is large.
        order = make_order("wholesale", ("A1", "10.00", 10), ("B2", "500.00", 2))
        self.assertEqual(order_total(order), Decimal("1095.00"))  # 1100.00 - 20.00 + 15.00

    def test_wholesale_shipping_is_flat_whatever_the_subtotal(self):
        for unit_price, expected in (("10.00", "25.00"), ("100.00", "115.00"), ("250.00", "265.00")):
            with self.subTest(unit_price=unit_price):
                order = make_order("wholesale", ("A1", unit_price, 1))
                self.assertEqual(order_total(order), Decimal(expected))

    def test_empty_order(self):
        self.assertEqual(order_total(make_order("regular")), Decimal("5.00"))
        self.assertEqual(order_total(make_order("member")), Decimal("0.00"))
        self.assertEqual(order_total(make_order("wholesale")), Decimal("15.00"))

    def test_unknown_customer_type_raises_value_error(self):
        for customer in ("vip", "Member", "Wholesale", "", None):
            with self.subTest(customer=customer):
                with self.assertRaises(ValueError):
                    order_total(make_order(customer, ("A1", "12.50", 2)))

    def test_customer_type_is_checked_before_lines_are_read(self):
        # A bad price would raise decimal.InvalidOperation, which is not a
        # ValueError; the customer check must come first.
        order = make_order("vip", ("A1", "not a price", 1))
        with self.assertRaises(ValueError):
            order_total(order)

    def test_does_not_modify_the_order(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                order = make_order(customer, ("A1", "12.50", 12), ("B2", "3.10", 3))
                before = copy.deepcopy(order)
                order_total(order)
                receipt_lines(order)
                discount_breakdown(order)
                self.assertEqual(order, before)


class ReceiptLinesTest(unittest.TestCase):
    def test_example_from_the_spec(self):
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

    def test_member_with_several_lines(self):
        order = make_order("member", ("A1", "12.50", 2), ("B2", "3.10", 3))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 2 @ 12.50 = 25.00",
                "B2 x 3 @ 3.10 = 9.30",
                "Subtotal: 34.30",
                "Discount: 3.43",
                "Shipping: 0.00",
                "Total: 30.87",
            ],
        )

    def test_amounts_always_have_two_decimals(self):
        order = make_order("regular", ("A1", "4", 1), ("B2", "100.5", 1))
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 1 @ 4.00 = 4.00",
                "B2 x 1 @ 100.50 = 100.50",
                "Subtotal: 104.50",
                "Discount: 0.00",
                "Shipping: 0.00",
                "Total: 104.50",
            ],
        )

    def test_wholesale_discount_line_is_the_total_of_the_line_discounts(self):
        order = make_order(
            "wholesale", ("A1", "10.00", 10), ("B2", "5.00", 3), ("C3", "1.234", 10)
        )
        self.assertEqual(
            receipt_lines(order),
            [
                "A1 x 10 @ 10.00 = 100.00",
                "B2 x 3 @ 5.00 = 15.00",
                "C3 x 10 @ 1.23 = 12.34",
                "Subtotal: 127.34",
                "Discount: 22.47",  # 20.00 + 0.00 + 2.47
                "Shipping: 15.00",
                "Total: 119.87",
            ],
        )

    def test_discount_is_shown_rounded_half_up(self):
        lines = receipt_lines(make_order("member", ("A1", "25.05", 1)))
        self.assertEqual(lines[-3:], ["Discount: 2.51", "Shipping: 0.00", "Total: 22.54"])

    def test_empty_order_has_only_summary_lines(self):
        self.assertEqual(
            receipt_lines(make_order("regular")),
            ["Subtotal: 0.00", "Discount: 0.00", "Shipping: 5.00", "Total: 5.00"],
        )

    def test_unknown_customer_type_raises_value_error(self):
        with self.assertRaises(ValueError):
            receipt_lines(make_order("vip", ("A1", "12.50", 2)))

    def test_total_line_matches_order_total(self):
        orders = [
            make_order("regular", ("A1", "12.50", 2)),
            make_order("regular", ("A1", "99.99", 1), ("B2", "0.01", 1)),
            make_order("member", ("A1", "25.05", 1), ("B2", "7.77", 3)),
            make_order("member"),
            make_order("wholesale", ("A1", "1.234", 10), ("B2", "99.99", 9)),
            make_order("wholesale"),
        ]
        for order in orders:
            with self.subTest(order=order):
                self.assertEqual(receipt_lines(order)[-1], f"Total: {order_total(order)}")


class DiscountBreakdownTest(unittest.TestCase):
    def test_regular_customer_gets_zero_on_every_line(self):
        order = make_order("regular", ("A1", "200.00", 1), ("B2", "3.10", 30))
        self.assertEqual(discount_breakdown(order), [Decimal("0.00"), Decimal("0.00")])

    def test_entries_are_decimals_in_cents(self):
        order = make_order("member", ("A1", "25.00", 1), ("B2", "4", 1))
        breakdown = discount_breakdown(order)
        self.assertTrue(all(isinstance(entry, Decimal) for entry in breakdown))
        self.assertEqual([str(entry) for entry in breakdown], ["2.50", "0.40"])
        self.assertEqual(
            [str(entry) for entry in discount_breakdown(make_order("regular", ("A1", "1", 1)))],
            ["0.00"],
        )

    def test_member_gets_ten_percent_of_each_line_in_line_order(self):
        order = make_order("member", ("A1", "12.50", 2), ("B2", "3.10", 3))
        self.assertEqual(discount_breakdown(order), [Decimal("2.50"), Decimal("0.93")])

    def test_member_line_discount_rounds_half_up(self):
        # 10% of 25.05 is 2.505: half-up gives 2.51 (half-even would give 2.50).
        order = make_order("member", ("A1", "25.05", 1))
        self.assertEqual(discount_breakdown(order), [Decimal("2.51")])

    def test_member_breakdown_can_differ_from_the_receipt_discount(self):
        # The original rule (10% of the subtotal, rounded once) still sets the member
        # Discount line; the change request defines each breakdown entry as 10% of its
        # line, rounded on its own. Here: 0.005 + 0.005 rounds to 0.01 + 0.01 line by
        # line, but 10% of the 0.10 subtotal is 0.01.
        order = make_order("member", ("A1", "0.05", 1), ("B2", "0.05", 1))
        self.assertEqual(discount_breakdown(order), [Decimal("0.01"), Decimal("0.01")])
        self.assertEqual(receipt_lines(order)[-3], "Discount: 0.01")

    def test_wholesale_discounts_only_lines_of_qty_10_or_more(self):
        order = make_order(
            "wholesale", ("A1", "10.00", 9), ("B2", "10.00", 10), ("C3", "10.00", 11)
        )
        self.assertEqual(
            discount_breakdown(order), [Decimal("0.00"), Decimal("20.00"), Decimal("22.00")]
        )

    def test_wholesale_line_discount_is_rounded_to_cents(self):
        # The line amount 1.234 x 10 = 12.34; 20% of it is 2.468, which rounds to 2.47.
        order = make_order("wholesale", ("A1", "1.234", 10))
        self.assertEqual(discount_breakdown(order), [Decimal("2.47")])

    def test_wholesale_breakdown_adds_up_to_the_receipt_discount(self):
        order = make_order(
            "wholesale", ("A1", "1.234", 10), ("B2", "99.99", 9), ("C3", "0.07", 25)
        )
        total_of_lines = sum(discount_breakdown(order), Decimal("0.00"))
        self.assertEqual(receipt_lines(order)[-3], f"Discount: {total_of_lines}")

    def test_empty_order_has_an_empty_breakdown(self):
        for customer in ("regular", "member", "wholesale"):
            with self.subTest(customer=customer):
                self.assertEqual(discount_breakdown(make_order(customer)), [])

    def test_unknown_customer_type_raises_value_error(self):
        # Checked before the lines are read, as for the other two functions.
        for order in (
            make_order("vip", ("A1", "12.50", 2)),
            make_order("vip", ("A1", "not a price", 1)),
        ):
            with self.subTest(order=order):
                with self.assertRaises(ValueError):
                    discount_breakdown(order)


if __name__ == "__main__":
    unittest.main()
