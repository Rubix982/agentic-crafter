Money needs `Decimal`, not `float`. The function should validate its inputs and round once, at the end, to the target currency's minor unit.

```python
from decimal import Decimal, ROUND_HALF_EVEN, InvalidOperation
from typing import Mapping, Union

Number = Union[Decimal, int, str]

# ISO 4217 minor units; anything not listed defaults to 2.
_MINOR_UNITS = {"JPY": 0, "KRW": 0, "BHD": 3, "KWD": 3, "JOD": 3, "TND": 3}


def _to_decimal(value, name: str) -> Decimal:
    if isinstance(value, float):
        value = str(value)  # shortest repr, avoids 0.1000000000000000055...
    try:
        d = Decimal(value)
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(f"invalid {name}: {value!r}") from None
    if not d.is_finite():
        raise ValueError(f"{name} must be finite, got {value!r}")
    return d


def convert(
    amount: Number,
    from_currency: str,
    to_currency: str,
    rates: Mapping[str, Number],
    *,
    rounding: str = ROUND_HALF_EVEN,
) -> Decimal:
    """Convert `amount` between currencies.

    rates[code] is the USD value of one unit of `code`
    (e.g. rates["EUR"] = "1.08" means 1 EUR = 1.08 USD).
    Returns a Decimal quantized to the target currency's minor unit.
    """
    if isinstance(amount, float):
        raise TypeError("amount must be Decimal, int or str, not float")
    amt = _to_decimal(amount, "amount")
    src, dst = from_currency.strip().upper(), to_currency.strip().upper()

    def rate(code: str) -> Decimal:
        if code not in rates:
            raise KeyError(f"no exchange rate for {code!r}")
        r = _to_decimal(rates[code], f"rate for {code}")
        if r <= 0:
            raise ValueError(f"rate for {code} must be positive, got {r}")
        return r

    result = amt if src == dst else amt * rate(src) / rate(dst)

    exponent = Decimal(1).scaleb(-_MINOR_UNITS.get(dst, 2))
    return result.quantize(exponent, rounding=rounding)
```

```python
>>> convert("100.00", "EUR", "JPY", {"EUR": "1.08", "JPY": "0.0067"})
Decimal('16119')
```

**Design notes:**

- **Direction:** Each rate is "USD per unit," so the formula is `amount × rate[from] / rate[to]`. Getting this backwards is the most common bug, so add a test that pins it down.
- **No floats in amounts:** The function rejects float amounts outright. It tolerates float rates by converting them through `str()`. A better fix is to parse your rate feed with `json.loads(..., parse_float=Decimal)`.
- **Fail loudly:** A missing currency or a zero or negative rate raises an error. It never silently defaults to 1.
- **Rounding policy is a business decision.** Confirm two things with finance:
  - Half-even versus half-up. Many tax authorities expect half-up.
  - Whether to round per line item or on the invoice total. Rounding per line and then summing can differ from converting the total by a few minor units.
- **Auditability:** Store the exact rates, their source, and a timestamp with the invoice. Never re-convert a historical invoice using today's rates.
- **Cross rates:** Going EUR→USD→JPY can differ slightly from a directly quoted EUR/JPY rate. That is usually acceptable, but document it.
- **Minor units:** The table above is a stub. In production, use a maintained source such as the ISO 4217 data or the `babel` package.