import copy
import unittest
from decimal import Decimal

from pricing import order_total, receipt_lines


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

    def test_empty_order(self):
        self.assertEqual(order_total(make_order("regular")), Decimal("5.00"))
        self.assertEqual(order_total(make_order("member")), Decimal("0.00"))

    def test_unknown_customer_type_raises_value_error(self):
        for customer in ("vip", "Member", "", None):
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
        order = make_order("member", ("A1", "12.50", 2), ("B2", "3.10", 3))
        before = copy.deepcopy(order)
        order_total(order)
        receipt_lines(order)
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
        ]
        for order in orders:
            with self.subTest(order=order):
                self.assertEqual(receipt_lines(order)[-1], f"Total: {order_total(order)}")


if __name__ == "__main__":
    unittest.main()
