```python
from decimal import Decimal, ROUND_HALF_UP

# ISO 4217 minor units. Any currency not listed uses 2.
MINOR_UNITS = {"JPY": 0, "KRW": 0, "BHD": 3, "KWD": 3}

def convert(amount: Decimal, from_currency: str, to_currency: str,
            rates: dict[str, Decimal]) -> Decimal:
    """Convert amount and round half-up to to_currency's minor unit.

    rates[c] is the value in US dollars of one unit of currency c.
    """
    if not isinstance(amount, Decimal):
        raise TypeError(f"amount must be Decimal, got {type(amount).__name__}")
    if from_currency == to_currency:
        result = amount
    else:
        result = amount * _rate(rates, from_currency) / _rate(rates, to_currency)
    step = Decimal(1).scaleb(-MINOR_UNITS.get(to_currency, 2))  # 0.01, 1, 0.001
    return result.quantize(step, rounding=ROUND_HALF_UP)

def _rate(rates: dict[str, Decimal], currency: str) -> Decimal:
    try:
        rate = rates[currency]
    except KeyError:
        raise ValueError(f"no exchange rate for {currency!r}") from None
    if not isinstance(rate, Decimal) or rate <= 0:
        raise ValueError(f"bad rate for {currency!r}: {rate!r}")
    return rate
```

**Design choices:**

- **Money uses `Decimal`, never `float`.** Floats are refused rather than converted, because `Decimal(0.1)` silently becomes `0.1000000000000000055…`. Turn rates into `Decimal` once, where you load them. For example, `json.loads(body, parse_float=Decimal)` means a float never reaches the billing code.
- **A missing or zero rate raises an error.** It doesn't quietly fall back to 1. An invoice with the wrong amount does more harm than one that fails to generate.
- **Rounding happens once, here.** It rounds half-up to the target currency's minor unit, so yen get 0 decimals and dinars get 3. Your finance or legal rules may say otherwise (half-even, or rounding only the invoice total instead of each line). If so, change it in this one place. Rounding each line versus rounding the total can differ by a cent, so decide that rule on purpose.
- **Same currency skips the rate lookup.** A USD→USD invoice still works even if `rates` has no `"USD"` entry.
- **Keep a record of the rates you used.** Store them, or a timestamp for them, with each invoice so the amount can be reproduced later.

**A check you can do by hand:**

```python
rates = {"EUR": Decimal("1.10"), "GBP": Decimal("1.30"), "JPY": Decimal("0.0067")}
assert convert(Decimal("10"), "EUR", "GBP", rates) == Decimal("8.46")
# 10 × 1.10 = 11.00 USD; 11 / 1.30 = 8.4615… → 8.46
assert convert(Decimal("100"), "EUR", "JPY", rates) == Decimal("16418")
# 110 / 0.0067 = 16417.91… → 16418 (yen have no decimals)
assert convert(Decimal("0.125"), "USD", "USD", rates) == Decimal("0.13")
# half-up; half-even would give 0.12
```

`convert(Decimal("5"), "EUR", "CHF", rates)` raises `ValueError: no exchange rate for 'CHF'`.

Sources: King, "Parse, don't validate" (convert the rates to `Decimal` once, at load time).