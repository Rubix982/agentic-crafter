"""style.static-or-dynamic-types, toward static at the boundaries: annotate the functions where data enters.
Python does not enforce annotations at run time; a checker (mypy, pyright) reports the bad call below before the code runs."""
from decimal import Decimal

# before: nothing says what price is; a string from a CSV multiplies "fine"
def line_total_before(price, qty):
    return price * qty

# after: the boundary says what it takes, and the CSV value is converted where it enters
def line_total_after(price: Decimal, qty: int) -> Decimal:
    return price * qty

def read_row(row: dict[str, str]) -> tuple[Decimal, int]:
    return Decimal(row["price"]), int(row["qty"])

if __name__ == "__main__":
    row = {"price": "2.50", "qty": "3"}
    assert line_total_before(row["price"], int(row["qty"])) == "2.502.502.50"   # wrong, and no error
    assert line_total_after(*read_row(row)) == Decimal("7.50")
    assert line_total_after.__annotations__ == {"price": Decimal, "qty": int, "return": Decimal}
    print("ok: before silently returns '2.502.502.50'; after converts at the edge and declares its types for a checker")
