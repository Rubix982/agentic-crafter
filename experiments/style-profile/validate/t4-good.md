```python
def domestic_shipping(weight_kg):
    return round(5.0 + 1.2 * weight_kg, 2)

def domestic_express_shipping(weight_kg):
    return round((5.0 + 1.2 * weight_kg) * 1.5, 2)

def international_shipping(weight_kg):
    return round(15.0 + 3.5 * weight_kg, 2)

def international_express_shipping(weight_kg):
    return round((15.0 + 3.5 * weight_kg) * 1.5, 2)
```
