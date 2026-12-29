"""style.class-responsibility, toward smaller classes: describe the class in a sentence; split where the sentence needs "and".
"An invoice computes its total AND renders itself as HTML": two reasons to change, so two pieces."""

# before
class InvoiceBefore:
    def __init__(self, lines): self.lines = lines          # (description, qty, unit_price)
    def total(self): return sum(q * p for _, q, p in self.lines)
    def to_html(self):
        rows = "".join(f"<tr><td>{d}</td><td>{q * p:.2f}</td></tr>" for d, q, p in self.lines)
        return f"<table>{rows}<tr><td>Total</td><td>{self.total():.2f}</td></tr></table>"

# after: the invoice answers for money; presentation changes elsewhere
class Invoice:
    def __init__(self, lines): self.lines = lines
    def total(self): return sum(q * p for _, q, p in self.lines)

def invoice_html(inv):
    rows = "".join(f"<tr><td>{d}</td><td>{q * p:.2f}</td></tr>" for d, q, p in inv.lines)
    return f"<table>{rows}<tr><td>Total</td><td>{inv.total():.2f}</td></tr></table>"

if __name__ == "__main__":
    lines = [("Widget", 3, 2.5), ("Gadget", 1, 10.0)]
    a, b = InvoiceBefore(lines), Invoice(lines)
    assert a.total() == b.total() == 17.5 and a.to_html() == invoice_html(b)
    print("ok: same output; a change to the HTML no longer touches the invoice class")
