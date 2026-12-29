Use `Decimal` for the money. Fail loudly if a rate is missing or wrong. Leave rounding to the point where the amount goes onto the invoice.

```python
from decimal import Decimal

def convert(amount: Decimal, from_currency: str, to_currency: str,
            rates: dict[str, Decimal]) -> Decimal:
    """Convert amount between currencies.

    rates[code] is the value of one unit of `code` in US dollars.
    Returns an unrounded Decimal: round once, on the invoice line.
    """
    if not isinstance(amount, Decimal):
        raise TypeError(f"amount must be Decimal, got {type(amount).__name__}")
    if from_currency == to_currency:
        return amount
    in_usd = amount * _rate(rates, from_currency)
    return in_usd / _rate(rates, to_currency)

def _rate(rates: dict[str, Decimal], code: str) -> Decimal:
    try:
        rate = rates[code]
    except KeyError:
        raise ValueError(f"no exchange rate for {code!r}") from None
    if not isinstance(rate, Decimal) or rate <= 0:
        raise ValueError(f"bad rate for {code!r}: {rate!r}")
    return rate
```

**Why it's built this way**

- **No floats.** `0.1 + 0.2 != 0.3`, and those errors show up as cent differences that customers notice. Turn rates into `Decimal` once, when you load them, for example `json.loads(text, parse_float=Decimal)`. Then nothing past that point ever holds a float. Rejecting floats here makes a missed conversion fail straight away.
- **A missing rate is an error, never a default.** Code like `rates.get(code, 1)` would quietly bill 10,000 yen as 10,000 dollars. A zero or negative rate is also rejected, because it means the rate feed is broken.
- **No rounding inside `convert`.** If it rounded, every conversion and every sum after it would add its own rounding error. Round once, when the amount goes onto the invoice, using the currency's minor unit: `amount.quantize(Decimal("0.01"), ROUND_HALF_UP)` for EUR or USD, but `Decimal("1")` for JPY and `Decimal("0.001")` for KWD. Whether ties round half-up or half-even is a choice for finance to make, not for this function.
- **Multiply first, then divide.** Converting through USD this way loses the least precision.
- **USD has to be in `rates`** (`"USD": Decimal(1)`) if you convert to or from it. Converting a currency to itself always works.

Separately from the code: an invoice that has been converted should record the rate and the time it was fetched. Then the figure can be checked later, after the rates have moved.

**A check you can do by hand**

```python
from decimal import Decimal as D
rates = {"EUR": D("1.08"), "GBP": D("1.35")}

# 100 EUR -> 100 × 1.08 = 108 USD -> 108 / 1.35 = 80 GBP
assert convert(D("100"), "EUR", "GBP", rates) == D("80")

convert(D("100"), "EUR", "JPY", rates)   # ValueError: no exchange rate for 'JPY'
convert(100.0, "EUR", "GBP", rates)      # TypeError: amount must be Decimal, got float
```

Sources: The Pragmatic Programmer, "Dead Programs Tell No Lies"; King, "Parse, don't validate".