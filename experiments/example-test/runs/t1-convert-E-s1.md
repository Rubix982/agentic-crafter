I used `Decimal` throughout. Floats can't hold 0.1 exactly, and on invoices that error eventually shows up as a total that's a cent off.

```python
from decimal import Decimal, ROUND_HALF_UP

# Digits after the decimal point (ISO 4217); any currency not listed uses 2.
_MINOR_UNITS = {"JPY": 0, "KRW": 0, "CLP": 0, "BHD": 3, "KWD": 3, "OMR": 3, "TND": 3}

def convert(amount: Decimal, from_currency: str, to_currency: str,
            rates: dict[str, Decimal]) -> Decimal:
    """Convert amount and round half-up to to_currency's smallest unit.

    rates[c] is what ONE unit of c is worth in USD, e.g. {"EUR": Decimal("1.08")}.
    """
    if not isinstance(amount, Decimal):
        raise TypeError(f"amount must be Decimal, got {type(amount).__name__}")

    usd_value = {"USD": Decimal(1), **rates}

    def rate(code: str) -> Decimal:
        r = usd_value.get(code)
        if r is None:
            raise ValueError(f"no exchange rate for {code!r}")
        if not isinstance(r, Decimal) or r <= 0:
            raise ValueError(f"invalid rate for {code!r}: {r!r}")
        return r

    from_rate, to_rate = rate(from_currency), rate(to_currency)
    if from_currency == to_currency:
        return amount                      # don't send it through USD and back

    result = amount * from_rate / to_rate  # one rounding, at the end
    places = _MINOR_UNITS.get(to_currency, 2)
    return result.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
```

**Design choices:**

- **A missing rate raises an error.** It never falls back to 1.0 or 0. A fallback would treat 10 yen as 10 dollars and print the wrong total with no warning. Let the request handler or job turn the error into a failed invoice.
- **Floats are rejected, not converted.** Convert rates to `Decimal` once, where you load them: `json.loads(body, parse_float=Decimal)`. That way no float ever reaches this function.
- **Rounding uses each currency's own digits.** Yen has none and dinar has three, so a fixed 2 places would be wrong for both.

**Points to agree with finance before shipping:**

1. **Which way the rates go.** The function assumes "USD per unit". Many rate feeds give "units per USD". If yours does, every result will be wrong, not just slightly off. Compare one rate from the feed by hand against a known exchange rate.
2. **Rounding rule.** I used half-up, which many tax authorities expect. `Decimal`'s default is half-even (banker's rounding). Which one is correct depends on the jurisdiction.
3. **Line items or total.** Converting each line and then adding up can differ by a cent from converting the total. Pick one approach and use it everywhere.
4. **Same currency.** The amount comes back unrounded. This assumes it is already in that currency's smallest unit.

**Check by hand:**

```python
rates = {"EUR": Decimal("1.08"), "GBP": Decimal("1.27"), "JPY": Decimal("0.0067")}
assert convert(Decimal("100"), "EUR", "JPY", rates) == Decimal("16119")
# 100 × 1.08 = 108 USD; 108 / 0.0067 = 16119.40… → 0 decimals → 16119
assert convert(Decimal("10"), "GBP", "EUR", rates) == Decimal("11.76")
# 10 × 1.27 = 12.70 USD; 12.70 / 1.08 = 11.7592… → 11.76
convert(Decimal("5"), "EUR", "CHF", rates)   # ValueError: no exchange rate for 'CHF'
```

Sources: The Pragmatic Programmer, "Crash Early"; King, "Parse, don't validate".