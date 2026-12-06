```python
def _shipping(base, per_kg, weight_kg, express: bool = False):
    cost = base + per_kg * weight_kg
    return round(cost * 1.5 if express else cost, 2)

def domestic_shipping(weight_kg, express=False):
    return _shipping(5.0, 1.2, weight_kg, express)

def international_shipping(weight_kg, express=False):
    return _shipping(15.0, 3.5, weight_kg, express)
```
