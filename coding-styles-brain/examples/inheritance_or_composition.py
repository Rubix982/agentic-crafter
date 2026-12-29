"""style.inheritance-or-composition, toward composed: hold the collaborator and forward only what the class means to offer.
A subclass inherits the parent's whole interface, including operations that break its own rules."""

# before: a stack that is a list, so callers can insert anywhere and break last-in-first-out
class StackBefore(list):
    def push(self, x): self.append(x)

# after: a stack that has a list and exposes only stack operations
class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self): return self._items.pop()
    def __len__(self): return len(self._items)

if __name__ == "__main__":
    a, b = StackBefore(), Stack()
    for x in (1, 2, 3): a.push(x); b.push(x)
    assert a.pop() == b.pop() == 3
    a.insert(0, 99)                       # allowed: inherited from list, and now the bottom of the stack is wrong
    assert not hasattr(b, "insert")       # not offered: the stack's rule cannot be bypassed
    print("ok: same push/pop; only the composed stack keeps its own rule")
