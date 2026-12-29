"""style.comments, toward fewer comments: delete comments that restate the code; keep the one that says why."""
import math

# before: every line narrated, the one non-obvious fact missing
def net_price_before(price, qty):
    # multiply price by quantity
    total = price * qty
    # if the quantity is 10 or more
    if qty >= 10:
        # take off 5 percent
        total = total * 0.95
    # return the total
    return total

# after: names carry the what; the comment carries the why
BULK_QTY, BULK_DISCOUNT = 10, 0.05

def net_price_after(price, qty):
    total = price * qty
    if qty >= BULK_QTY:
        # per order line, not per order: the price list's terms (an outside constraint, not a choice)
        total *= 1 - BULK_DISCOUNT
    return total

if __name__ == "__main__":
    for p, q in [(2.0, 1), (2.0, 9), (2.0, 10), (19.99, 25)]:
        assert math.isclose(net_price_before(p, q), net_price_after(p, q))
    print("ok: same results; four narrating comments gone, one reason kept")
