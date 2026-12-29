```python
from decimal import Decimal, ROUND_HALF_UP, localcontext

# ISO 4217 minor units for non-2-decimal currencies.
# In production, load this from a maintained source such as Babel.
MINOR_UNITS = {"JPY": 0, "KRW": 0, "CLP": 0, "ISK": 0, "VND": 0,
               "BHD": 3, "KWD": 3, "OMR": 3, "JOD": 3, "TND": 3}

def _dec(value, what):
    if isinstance(value, float):
        raise TypeError(f"{what} must be Decimal, str or int, not float")
    d = Decimal(value)
    if not d.is_finite():
        raise ValueError(f"{what} is not finite: {value!r}")
    return d

def _rate(code, rates):
    if code in rates:
        r = _dec(rates[code], f"rate for {code}")
    elif code == "USD":
        r = Decimal(1)
    else:
        raise KeyError(f"no exchange rate for {code}")
    if r <= 0:
        raise ValueError(f"rate for {code} must be positive, got {r}")
    return r

def convert(amount, from_currency, to_currency, rates, rounding=ROUND_HALF_UP):
    """Convert `amount` from one currency to another.

    rates[code] is the USD value of ONE unit of `code`,
    e.g. {"EUR": "1.08"} means 1 EUR = 1.08 USD.
    Returns a Decimal rounded to the target currency's minor unit.
    """
    src = from_currency.strip().upper()
    dst = to_currency.strip().upper()
    amt = _dec(amount, "amount")
    quantum = Decimal(1).scaleb(-MINOR_UNITS.get(dst, 2))

    if src == dst:
        return amt.quantize(quantum, rounding=rounding)

    with localcontext() as ctx:
        ctx.prec = 34
        # Multiply before dividing, and round once at the end.
        result = amt * _rate(src, rates) / _rate(dst, rates)
        return result.quantize(quantum, rounding=rounding)
```

**Design notes:**

- **Decimal only.** Floats are rejected on purpose, because `0.1 + 0.2` does not belong on an invoice. If rates come from a JSON API, parse with `json.loads(s, parse_float=Decimal)`.
- **Rate direction is documented.** "Value in USD" is easy to invert by accident. The docstring includes a concrete example, and you should add a test such as `convert("100", "EUR", "USD", {"EUR": "1.08"}) == Decimal("108.00")`.
- **Cross rates go through USD.** The formula is `amount × rate[src] / rate[dst]`. USD defaults to 1 if it's missing from the map.
- **Minor units matter.** JPY has no decimals and KWD has three. Hard-coding two decimals will produce invalid amounts for those currencies.
- **Rounding is a business decision.** `ROUND_HALF_UP` is the usual invoicing expectation. Some jurisdictions or accounting teams want `ROUND_HALF_EVEN`, so it's a parameter. Also decide explicitly whether you round per line item or on the total, because the two can differ by a cent.
- **Auditability is outside this function but critical.** Store the rate snapshot (value, source, timestamp) on the invoice itself. Never re-fetch rates to re-render an old invoice.
- **Fail loudly.** Unknown currencies, zero or negative rates, and NaN or Infinity all raise errors. Silently converting at a bad rate is far worse than a failed request.