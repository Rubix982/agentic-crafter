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

I replaced the `express` flag with separate standard and express functions, so callers now pick the function instead of passing `True`/`False`. Each rate formula and the `1.5` express multiplier appear only twice, so I left them inline rather than extracting a helper. I added no weight validation because `weight_kg` should already have been checked where the input entered the system.