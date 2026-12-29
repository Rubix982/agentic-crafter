"""style.simple-not-easy, simpler in Hickey's sense: use values instead of shared mutable state, even where the mutable
version is easier to type. Python's mutable default argument is the classic case: the list is shared between calls."""

# before: easy to write, but every call that omits `tags` shares one list
def tag_before(item, tags=[]):
    tags.append(item)
    return tags

# after: each call gets its own value
def tag_after(item, tags=()):
    return (*tags, item)

if __name__ == "__main__":
    assert tag_before("a") == ["a"]
    assert tag_before("b") == ["a", "b"]          # state leaked from the previous call
    assert tag_after("a") == ("a",) and tag_after("b") == ("b",)
    assert tag_after("c", ("a", "b")) == ("a", "b", "c")
    print("ok: before leaks state between calls; after returns a fresh value each time")
