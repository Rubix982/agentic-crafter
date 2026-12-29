"""style.where-state-lives, toward functional: compute a new value instead of updating the caller's.
This changes what callers see (they no longer get their dict changed), so callers that relied on it must use the return value."""

# before: the function changes the dict it was given
def apply_discount_before(order, pct):
    order["total"] = order["total"] * (1 - pct)
    return order

# after: the input is left alone; a new value comes back
def apply_discount_after(order, pct):
    return {**order, "total": order["total"] * (1 - pct)}

if __name__ == "__main__":
    a = {"id": 1, "total": 100.0}; b = {"id": 1, "total": 100.0}
    ra, rb = apply_discount_before(a, 0.1), apply_discount_after(b, 0.1)
    assert ra == rb == {"id": 1, "total": 90.0}
    assert a["total"] == 90.0      # before: the caller's order changed under it
    assert b["total"] == 100.0     # after: it did not
    print("ok: same result; only the before version changes its argument")
