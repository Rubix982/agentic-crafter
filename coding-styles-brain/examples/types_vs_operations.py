"""style.types-vs-operations, procedural to object-oriented: one class per kind instead of a switch in every operation.
Choose by what you add more often: new kinds favour classes (one new class); new operations favour functions (one new function)."""
import math

# before: data plus one function per operation, each switching on the kind
def area(s):
    if s["kind"] == "circle": return math.pi * s["r"] ** 2
    if s["kind"] == "rect": return s["w"] * s["h"]
    raise ValueError(s["kind"])

def perimeter(s):
    if s["kind"] == "circle": return 2 * math.pi * s["r"]
    if s["kind"] == "rect": return 2 * (s["w"] + s["h"])
    raise ValueError(s["kind"])
# a new kind (triangle) means editing both functions above

# after: each kind carries its own operations
class Circle:
    def __init__(self, r): self.r = r
    def area(self): return math.pi * self.r ** 2
    def perimeter(self): return 2 * math.pi * self.r

class Rect:
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
    def perimeter(self): return 2 * (self.w + self.h)
# a new kind is one new class; a new operation (say, bounding box) now means editing every class

if __name__ == "__main__":
    pairs = [({"kind": "circle", "r": 2}, Circle(2)), ({"kind": "rect", "w": 3, "h": 4}, Rect(3, 4))]
    for d, o in pairs:
        assert math.isclose(area(d), o.area()) and math.isclose(perimeter(d), o.perimeter())
    print("ok: same results; the switch moved into the kinds")
