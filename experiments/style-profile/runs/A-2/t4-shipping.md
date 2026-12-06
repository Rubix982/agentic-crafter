```python
EXPRESS_MULTIPLIER = 1.5

def _shipping_cost(base_fee, per_kg_rate, weight_kg, express):
    cost = base_fee + per_kg_rate * weight_kg
    if express:
        cost *= EXPRESS_MULTIPLIER
    return round(cost, 2)

def domestic_shipping(weight_kg, express):
    return _shipping_cost(base_fee=5.0, per_kg_rate=1.2, weight_kg=weight_kg, express=express)

def international_shipping(weight_kg, express):
    return _shipping_cost(base_fee=15.0, per_kg_rate=3.5, weight_kg=weight_kg, express=express)
```

The duplicated logic now lives in one private helper, so the only difference between the two functions is their rates. The express multiplier is a named constant instead of a repeated magic number. Both public function signatures and their results stay exactly the same, so existing callers don't need to change.