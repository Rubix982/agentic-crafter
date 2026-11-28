import unittest
from decimal import Decimal as D
import pricing
def o(kind, *lines): return {"customer": kind, "lines": [{"sku": s, "unit_price": p, "qty": q} for s, p, q in lines]}
class T(unittest.TestCase):
    def test_regular(self): self.assertEqual(pricing.order_total(o("regular", ("A", "10.00", 1))), D("15.00"))
    def test_member(self): self.assertEqual(pricing.order_total(o("member", ("A", "10.00", 1))), D("9.00"))
    def test_unknown_raises(self):  # brittle on purpose: v2 legitimately adds "wholesale"
        with self.assertRaises(ValueError): pricing.order_total(o("wholesale", ("A", "1.00", 1)))
    def test_parts_internal(self): self.assertEqual(pricing._parts(o("regular", ("A", "10.00", 1)))[2], D("5.00"))
