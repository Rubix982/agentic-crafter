"""style.changing-untested-code, toward safer: before changing code with no tests, pin what it does now (characterization
tests), bugs included, then refactor under them. Fix the bug as a separate, deliberate change."""

# legacy code nobody tested; it rounds the fee oddly and charges 0 at exactly 100 (probably a bug, but callers may rely on it)
def fee_legacy(amount):
    if amount > 100:
        f = amount * 0.029 + 0.3
    elif amount < 100:
        f = amount * 0.035
    else:
        f = 0
    return int(f * 100 + 0.5) / 100

# step 1: record current behaviour over interesting inputs, including the boundary
PINNED = {a: fee_legacy(a) for a in (0, 1, 50, 99.99, 100, 100.01, 250, 1000)}

# step 2: the refactor, which must reproduce every pinned value
def fee_refactored(amount):
    if amount == 100:
        return 0.0                      # kept on purpose: the boundary bug is pinned, to be fixed in its own change
    rate, fixed = (0.029, 0.3) if amount > 100 else (0.035, 0.0)
    return int((amount * rate + fixed) * 100 + 0.5) / 100

if __name__ == "__main__":
    assert PINNED[100] == 0             # the surprise the characterization test exposed
    for a, expected in PINNED.items():
        assert fee_refactored(a) == expected, (a, fee_refactored(a), expected)
    print("ok: the refactor matches all 8 pinned values, including the odd fee of 0 at exactly 100")
