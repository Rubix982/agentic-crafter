"""Held-out acceptance tests for spec1. The model never sees this file."""
import unittest
from decimal import Decimal as D
import pricing
def order(kind, *lines): return {"customer": kind, "lines": [{"sku": s, "unit_price": p, "qty": q} for s, p, q in lines]}
class V1(unittest.TestCase):
    def test_regular_small_pays_shipping(self): self.assertEqual(pricing.order_total(order("regular", ("A1", "12.50", 2))), D("30.00"))
    def test_regular_at_threshold_free_shipping(self): self.assertEqual(pricing.order_total(order("regular", ("B", "50.00", 2))), D("100.00"))
    def test_regular_just_under_threshold(self): self.assertEqual(pricing.order_total(order("regular", ("B", "99.99", 1))), D("104.99"))
    def test_member_discount_and_free_shipping(self): self.assertEqual(pricing.order_total(order("member", ("A", "20.00", 3), ("B", "5.00", 2))), D("63.00"))
    def test_member_rounding_half_up(self): self.assertEqual(pricing.order_total(order("member", ("C", "0.05", 1))), D("0.04"))  # 0.005 discount rounds HALF_UP to 0.01
    def test_empty_regular(self): self.assertEqual(pricing.order_total(order("regular")), D("5.00"))
    def test_unknown_type(self):
        with self.assertRaises(ValueError): pricing.order_total(order("vip", ("A", "1.00", 1)))
    def test_receipt_regular(self):
        self.assertEqual(pricing.receipt_lines(order("regular", ("A1", "12.50", 2))),
                         ["A1 x 2 @ 12.50 = 25.00", "Subtotal: 25.00", "Discount: 0.00", "Shipping: 5.00", "Total: 30.00"])
    def test_receipt_member(self):
        self.assertEqual(pricing.receipt_lines(order("member", ("A", "20.00", 3))),
                         ["A x 3 @ 20.00 = 60.00", "Subtotal: 60.00", "Discount: 6.00", "Shipping: 0.00", "Total: 54.00"])
if __name__ == "__main__": unittest.main()
