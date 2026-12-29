"""style.errors, toward functional: return a result the caller must look at, for failures the caller is expected to handle
(bad user input), and keep exceptions for the unexpected."""
from dataclasses import dataclass

# before: an expected failure is an exception the caller may forget to catch
def parse_age_before(text):
    age = int(text)                                   # raises ValueError on "abc"
    if not 0 <= age <= 150: raise ValueError("out of range")
    return age

# after: the failure is a value in the return type
@dataclass(frozen=True)
class Ok: value: int
@dataclass(frozen=True)
class Err: reason: str

def parse_age_after(text):
    if not text.strip().isdigit(): return Err(f"not a whole number: {text!r}")
    age = int(text)
    return Ok(age) if age <= 150 else Err(f"out of range: {age}")

if __name__ == "__main__":
    assert parse_age_before("42") == parse_age_after("42").value
    for bad in ("abc", "200"):
        try: parse_age_before(bad); raise AssertionError
        except ValueError: pass
        assert isinstance(parse_age_after(bad), Err)
    print("ok: same values; failures now come back as Err instead of exceptions")
