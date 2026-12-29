```python
from decimal import Decimal

def convert(amount: Decimal, from_currency: str, to_currency: str,
            rates: dict[str, Decimal]) -> Decimal:
    """Convert amount between currencies. Returns an unrounded Decimal.

    rates maps a code to the USD value of one unit, e.g.
    {"EUR": Decimal("1.08")}. USD may be left out.
    """
    if not isinstance(amount, Decimal):
        raise TypeError(f"amount must be Decimal, not {type(amount).__name__}")
    usd_per_from = _usd_value(from_currency, rates)
    usd_per_to = _usd_value(to_currency, rates)
    if from_currency == to_currency:
        return amount
    return amount * usd_per_from / usd_per_to   # multiply first, divide once


def _usd_value(currency: str, rates: dict[str, Decimal]) -> Decimal:
    if currency == "USD" and "USD" not in rates:
        return Decimal(1)
    try:
        rate = rates[currency]
    except KeyError:
        raise ValueError(f"no exchange rate for {currency!r}") from None
    if not isinstance(rate, Decimal) or rate <= 0:
        raise ValueError(f"invalid rate for {currency!r}: {rate!r}")
    return rate
```

**Why it's built this way:**

- **Decimal, never float.** `Decimal(0.1)` is really `0.1000000000000000055511…`, and on invoices that error ends up as a cent off. The function rejects floats instead of quietly converting them. If your rates come in as JSON, turn them into Decimals once, where they enter the service: `json.loads(body, parse_float=Decimal)`. Then nothing further in holds a float.
- **A missing currency or a zero or negative rate raises an error.** Falling back to 1.0 would give a wrong invoice that looks right. It's better for that invoice to fail so someone looks at it.
- **Same currency still checks the code.** It returns the amount unchanged, but only after looking up both codes. So a typo like `"EUQ"` fails instead of slipping through.
- **No rounding inside.** Round once, with `quantize`, to the target currency's minor units: 0 for JPY, 2 for USD, 3 for KWD. Two choices can move a total by a cent: rounding each line or only the total, and rounding half-up or half-even. Those are accounting rules, so settle them once and apply them in one place.
- **Rates are passed in, not fetched here.** That keeps the function pure and easy to test. Save the rates used, with their timestamp, on the invoice so you can rebuild it exactly later.

**A check you can do by hand:**

```python
rates = {"EUR": Decimal("1.10"), "GBP": Decimal("1.25")}
assert convert(Decimal("100"), "EUR", "GBP", rates) == Decimal("88")
assert convert(Decimal("5"), "GBP", "USD", rates) == Decimal("6.25")
```

- 100 EUR × 1.10 = 110.00 USD, and 110.00 ÷ 1.25 = 88 GBP.
- 5 GBP × 1.25 = 6.25 USD. USD isn't in `rates`, so it counts as 1.
- `convert(100.0, "EUR", "GBP", rates)` raises `TypeError`, because 100.0 is a float.

Sources: King, "Parse, don't validate" (convert at the boundary); Hunt & Thomas, *The Pragmatic Programmer* ("Crash Early").