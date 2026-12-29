"""style.parse-at-the-boundary, toward type-driven: parse untrusted input once, at the edge, into a type that cannot be invalid.
Checks scattered through the code ("shotgun parsing") can act on part of the input before a later check rejects it."""
from dataclasses import dataclass

# before: each step checks what it needs, and the first step has already acted when the second rejects the input
def signup_before(raw, sent):
    if "@" in raw.get("email", ""):
        sent.append(raw["email"])                     # welcome mail already queued...
    if not raw.get("age", "").isdigit() or int(raw["age"]) < 13:
        raise ValueError("bad age")                   # ...then the signup is rejected

# after: one parse at the boundary; everything past it receives a valid Signup or nothing
@dataclass(frozen=True)
class Signup:
    email: str
    age: int
    @staticmethod
    def parse(raw):
        email, age = raw.get("email", ""), raw.get("age", "")
        if "@" not in email: raise ValueError("bad email")
        if not age.isdigit() or int(age) < 13: raise ValueError("bad age")
        return Signup(email, int(age))

def signup_after(raw, sent):
    s = Signup.parse(raw)
    sent.append(s.email)

if __name__ == "__main__":
    good, bad = {"email": "a@b.org", "age": "30"}, {"email": "kid@b.org", "age": "9"}
    s1, s2 = [], []
    signup_before(good, s1); signup_after(good, s2); assert s1 == s2 == ["a@b.org"]
    s1, s2 = [], []
    for f, s in ((signup_before, s1), (signup_after, s2)):
        try: f(bad, s)
        except ValueError: pass
    assert s1 == ["kid@b.org"] and s2 == []          # before: a rejected signup still got mail
    print("ok: same for valid input; invalid input is now rejected before anything happens")
