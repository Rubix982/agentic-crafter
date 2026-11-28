from decimal import Decimal, ROUND_HALF_UP
CENT = Decimal("0.01")
def _c(x): return x.quantize(CENT, rounding=ROUND_HALF_UP)
def _line_amount(l): return Decimal(l["unit_price"]) * l["qty"]
def _line_discount(kind, l):
    if kind == "member": return _c(_line_amount(l) * Decimal("0.10"))
    if kind == "wholesale": return _c(_line_amount(l) * Decimal("0.20")) if l["qty"] >= 10 else Decimal("0.00")
    return Decimal("0.00")
def discount_breakdown(order):
    kind = order["customer"]
    if kind not in ("regular", "member", "wholesale"): raise ValueError(kind)
    return [_line_discount(kind, l) for l in order["lines"]]
def _parts(order):
    kind = order["customer"]
    if kind not in ("regular", "member", "wholesale"): raise ValueError(kind)
    sub = sum((_line_amount(l) for l in order["lines"]), Decimal("0"))
    if kind == "member": disc = sub * Decimal("0.10")
    else: disc = sum(discount_breakdown(order), Decimal("0"))
    if kind == "wholesale": ship = Decimal("15.00")
    else: ship = Decimal("0") if kind == "member" or sub >= 100 else Decimal("5.00")
    return _c(sub), _c(disc), _c(ship)
def order_total(order):
    sub, disc, ship = _parts(order); return _c(sub - disc + ship)
def receipt_lines(order):
    sub, disc, ship = _parts(order)
    out = [f'{l["sku"]} x {l["qty"]} @ {_c(Decimal(l["unit_price"]))} = {_c(_line_amount(l))}' for l in order["lines"]]
    return out + [f"Subtotal: {sub}", f"Discount: {disc}", f"Shipping: {ship}", f"Total: {_c(sub - disc + ship)}"]
