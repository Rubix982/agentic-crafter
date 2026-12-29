"""style.function-arguments, toward simpler call sites: split a function on its boolean flag; group arguments that travel together."""
import csv, io, json
from dataclasses import dataclass

# before: a flag chooses between two jobs, and the caller's True means nothing at the call site
def export_before(rows, as_csv):
    if as_csv:
        out = io.StringIO(); w = csv.writer(out, lineterminator="\n")
        w.writerows(rows); return out.getvalue()
    return json.dumps(rows)

# after: two functions, each named for its job
def export_csv(rows):
    out = io.StringIO(); csv.writer(out, lineterminator="\n").writerows(rows); return out.getvalue()

def export_json(rows):
    return json.dumps(rows)

# and arguments that always travel together become one named type
def draw_before(x, y, w, h, colour): return f"{colour} box at ({x},{y}) {w}x{h}"
@dataclass(frozen=True)
class Box: x: int; y: int; w: int; h: int
def draw_after(box, colour): return f"{colour} box at ({box.x},{box.y}) {box.w}x{box.h}"

if __name__ == "__main__":
    rows = [["id", "name"], [1, "Ada"]]
    assert export_before(rows, True) == export_csv(rows) and export_before(rows, False) == export_json(rows)
    assert draw_before(1, 2, 3, 4, "red") == draw_after(Box(1, 2, 3, 4), "red")
    print("ok: same output; no flag argument, and four coordinates became one Box")
