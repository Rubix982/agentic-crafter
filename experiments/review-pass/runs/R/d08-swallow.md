**Verdict: request changes.** This change turns a crash at startup into giving every plan away for free.

**1. A failed load sets every price to 0 (the most costly problem).** If the file is missing, `PRICING` becomes `{}` and `price_for` returns 0 for every plan, so customers are billed nothing. The only sign is one warning logged at import time, and logging may not be set up yet at that point. You can't recover from a missing pricing file by guessing a default. Let startup fail. If other parts of the app must keep running, make billing raise an error rather than return 0.

**2. `except Exception` catches too much.** YAML syntax errors, permission errors, encoding errors and bugs in your own code all get the same silent `{}`. If some environments really have no file (local dev), catch only `FileNotFoundError`, behind an explicit setting, and let everything else raise.

**3. The file's structure isn't checked when it loads.** `or {}` handles an empty file. But if the top level is a list or a string, the file still loads and then fails on `.get` partway through a request. And because of `.get(plan, {}).get("monthly_cents", 0)`, a typo in a plan name or key also gives a price of 0. Check the shape once, at load time:

```python
def load_pricing_config(path):
    try:
        with open(path) as f:
            raw = yaml.safe_load(f)
    except (OSError, yaml.YAMLError) as e:
        raise RuntimeError(f"pricing config {path!r}: {e}") from e
    if not isinstance(raw, dict) or not raw:
        raise RuntimeError(f"pricing config {path!r}: expected a mapping of plans")
    prices = {}
    for plan, entry in raw.items():
        cents = entry.get("monthly_cents") if isinstance(entry, dict) else None
        if type(cents) is not int or cents < 0:
            raise RuntimeError(f"plan {plan!r}: monthly_cents must be an int >= 0")
        prices[plan] = cents
    return prices

def price_for(plan, prices):
    return prices[plan]   # unknown plan raises KeyError instead of returning 0
```

**4. The config loads at import, from a relative path.** `config/pricing.yaml` is resolved against the working directory, so "missing" often just means the process started in the wrong directory. Loading at import also makes this hard to test. Load it in `main`, with the path from an argument or environment variable, and pass the result in.

**5. No tests.** Add one each for a missing file, malformed YAML, a file with the wrong shape and an unknown plan. Each should raise; none should ever produce a price of 0.

If "resilient" means the service should still serve its other endpoints, put that recovery in one place: billing reports "pricing unavailable" and other requests carry on. Don't do it by defaulting prices.

Sources: *The Pragmatic Programmer*, "Dead Programs Tell No Lies" (crash early); Wlaschin, "Against Railway-Oriented Programming" (a missing config file should stop the program); King, "Parse, don't validate" (check input once, where it comes in).