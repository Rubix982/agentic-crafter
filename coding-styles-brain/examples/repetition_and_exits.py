"""style.repetition-and-exits, toward simpler: guard clauses for the special cases instead of nested conditionals and a result variable."""

# before: nesting and a variable carried to a single exit
def shipping_cost_before(order):
    result = None
    if order is not None:
        if order["items"]:
            if order["country"] == "US":
                result = 5
            else:
                result = 15
        else:
            result = 0
    else:
        result = 0
    return result

# after: each special case leaves early; the main case reads last and flat
def shipping_cost_after(order):
    if order is None or not order["items"]:
        return 0
    if order["country"] == "US":
        return 5
    return 15

if __name__ == "__main__":
    for o in [None, {"items": [], "country": "US"}, {"items": [1], "country": "US"}, {"items": [1], "country": "FR"}]:
        assert shipping_cost_before(o) == shipping_cost_after(o)
    print("ok: same results; three levels of nesting became two guard clauses")
