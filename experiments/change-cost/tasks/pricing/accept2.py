"""Held-out acceptance tests for spec2. The model never sees this file."""
import unittest
from decimal import Decimal as D
import pricing
def order(kind, *lines): return {"customer": kind, "lines": [{"sku": s, "unit_price": p, "qty": q} for s, p, q in lines]}
class V2(unittest.TestCase):
    def test_wholesale_bulk_line_discounted(self): self.assertEqual(pricing.order_total(order("wholesale", ("A", "2.00", 10))), D("31.00"))
    def test_wholesale_small_line_not_discounted(self): self.assertEqual(pricing.order_total(order("wholesale", ("A", "2.00", 9))), D("33.00"))
    def test_wholesale_mixed(self): self.assertEqual(pricing.order_total(order("wholesale", ("A", "10.00", 10), ("B", "5.00", 2))), D("105.00"))
    def test_wholesale_flat_shipping_even_when_large(self): self.assertEqual(pricing.order_total(order("wholesale", ("A", "100.00", 1))), D("115.00"))
    def test_breakdown_regular(self): self.assertEqual(pricing.discount_breakdown(order("regular", ("A", "10.00", 1), ("B", "3.00", 2))), [D("0.00"), D("0.00")])
    def test_breakdown_member(self): self.assertEqual(pricing.discount_breakdown(order("member", ("A", "20.00", 3), ("B", "5.00", 2))), [D("6.00"), D("1.00")])
    def test_breakdown_wholesale(self): self.assertEqual(pricing.discount_breakdown(order("wholesale", ("A", "10.00", 10), ("B", "5.00", 2))), [D("20.00"), D("0.00")])
    def test_receipt_wholesale(self):
        self.assertEqual(pricing.receipt_lines(order("wholesale", ("A", "10.00", 10), ("B", "5.00", 2))),
                         ["A x 10 @ 10.00 = 100.00", "B x 2 @ 5.00 = 10.00", "Subtotal: 110.00", "Discount: 20.00", "Shipping: 15.00", "Total: 105.00"])
    def test_v1_member_unchanged(self): self.assertEqual(pricing.order_total(order("member", ("A", "20.00", 3), ("B", "5.00", 2))), D("63.00"))
    def test_v1_regular_unchanged(self): self.assertEqual(pricing.order_total(order("regular", ("A1", "12.50", 2))), D("30.00"))
if __name__ == "__main__": unittest.main()
