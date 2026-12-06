```python
def domestic_standard_shipping(weight_kg: float) -> float:
    return round(5.0 + 1.2 * weight_kg, 2)


def domestic_express_shipping(weight_kg: float) -> float:
    return round((5.0 + 1.2 * weight_kg) * 1.5, 2)


def international_standard_shipping(weight_kg: float) -> float:
    return round(15.0 + 3.5 * weight_kg, 2)


def international_express_shipping(weight_kg: float) -> float:
    return round((15.0 + 3.5 * weight_kg) * 1.5, 2)
```

I replaced the `express` flag with separate standard and express functions, so callers must switch from `domestic_shipping(w, True)` to `domestic_express_shipping(w)`. I didn't extract a shared helper or a constant for the 1.5 multiplier because each repeated piece appears only twice. Express prices still round once on the unrounded total, so results match the original exactly.