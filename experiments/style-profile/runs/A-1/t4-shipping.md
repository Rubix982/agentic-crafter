```python
EXPRESS_MULTIPLIER = 1.5

def _shipping_cost(base_fee, rate_per_kg, weight_kg, express):
    cost = base_fee + rate_per_kg * weight_kg
    if express:
        cost *= EXPRESS_MULTIPLIER
    return round(cost, 2)

def domestic_shipping(weight_kg, express):
    return _shipping_cost(5.0, 1.2, weight_kg, express)

def international_shipping(weight_kg, express):
    return _shipping_cost(15.0, 3.5, weight_kg, express)
```

The duplicated calculation now lives in one helper, so each public function only states its own base fee and per-kg rate. The express multiplier is a named constant instead of a repeated magic number. The function signatures and results are unchanged, so existing callers keep working.