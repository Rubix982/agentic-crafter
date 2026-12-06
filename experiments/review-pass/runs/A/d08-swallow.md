# Review: request changes

This makes startup more resilient, but it trades a loud failure for a silent one. For pricing, the silent failure is the worse of the two.

## Blocking

**1. If the config is missing, every plan becomes free.**
When loading fails, `PRICING` is `{}`, so `price_for(plan)` returns `0` for every plan. The service starts and looks healthy, and the only sign of trouble is one warning line, while it quotes or bills $0. A crash at startup is easy to notice and fix. Lost revenue or wrong invoices are not. Pricing should fail closed.

**2. `except Exception` is far too broad.**
The PR says it handles a *missing* file, but this also hides:
- `yaml.YAMLError`: a typo in the config means everything is free
- `PermissionError` and `IsADirectoryError`: deployment problems that should stop the deploy

If a missing file is a real, expected case, catch only `FileNotFoundError`. Let everything else raise.

## Should fix

**3. The relative path is probably the real cause.**
`"config/pricing.yaml"` is looked up from the current working directory, not from the code's location. A "missing file" at startup is often just the process running from a different directory (systemd, cron, a test runner, a container `WORKDIR`). Build the path from the module's location, or make it explicit with an env var or CLI argument. That fixes the cause instead of hiding the symptom.

**4. There's no shape check, so errors show up later.**
`or {}` handles an empty file. But if the YAML's top level is a list or a string, or a plan's entry isn't a mapping, `.get` raises `AttributeError` inside `price_for` at request time instead of at startup. Check the structure once at load time. For example, require a dict of plan → `{monthly_cents: int}` and raise a clear error if it doesn't match.

**5. The warning may never be seen.**
This runs when the module is imported, which can happen before logging is set up. The one signal you kept may go nowhere.

## Minor / pre-existing

- `price_for` already returns `0` for unknown plans, so a typo in a plan name also means free. Consider raising `KeyError` or a custom `UnknownPlanError`.
- Loading at import time makes tests depend on the filesystem and rules out reloading. A lazy loader or explicit `init_pricing()` would help.

## Suggested direction

```python
CONFIG_PATH = Path(os.environ.get(
    "PRICING_CONFIG", Path(__file__).parent / "config" / "pricing.yaml"))

def load_pricing_config(path=CONFIG_PATH):
    with open(path) as f:               # let errors propagate
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected mapping, got {type(data).__name__}")
    return data
```

If some environments (local dev, certain tests) really need to run without the file, make that an explicit opt-in, such as `PRICING_ALLOW_MISSING=1` with clearly fake defaults. Don't make it the default behaviour in production.