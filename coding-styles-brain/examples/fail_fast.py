"""style.fail-fast, toward fail-fast: replace a silent default with an error at the point where the impossible happens.
Recovery belongs at one boundary (a request handler), not as a fallback value deep inside."""

RATES = {"EUR": 1.08, "GBP": 1.27}

# before: an unknown currency is silently treated as dollars, and the wrong total travels on
def to_usd_before(amount, currency):
    return amount * RATES.get(currency, 1.0)

# after: the impossible case stops here, with the reason
def to_usd_after(amount, currency):
    try:
        return amount * RATES[currency]
    except KeyError:
        raise ValueError(f"no exchange rate for {currency!r}") from None

if __name__ == "__main__":
    assert to_usd_before(10, "EUR") == to_usd_after(10, "EUR")
    assert to_usd_before(10, "JPY") == 10.0          # 10 yen reported as 10 dollars, no error
    try:
        to_usd_after(10, "JPY"); raise AssertionError("should have failed")
    except ValueError as e:
        assert "JPY" in str(e)
    print("ok: same for known currencies; the unknown one now fails loudly instead of passing a wrong total")
