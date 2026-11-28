import unittest
from decimal import Decimal as D
import pricing
def o(kind, *lines): return {"customer": kind, "lines": [{"sku": s, "unit_price": p, "qty": q} for s, p, q in lines]}
class T(unittest.TestCase):
    def test_regular(self): self.assertEqual(pricing.order_total(o("regular", ("A", "10.00", 1))), D("15.00"))
    def test_member(self): self.assertEqual(pricing.order_total(o("member", ("A", "10.00", 1))), D("9.00"))
    def test_wholesale(self): self.assertEqual(pricing.order_total(o("wholesale", ("A", "2.00", 10))), D("31.00"))
    def test_breakdown(self): self.assertEqual(pricing.discount_breakdown(o("member", ("A", "20.00", 1))), [D("2.00")])
