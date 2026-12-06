"""E-071: writes briefs.json, ten review requests, each a diff with one seeded design problem (key in `issue`, `found_if`).
Only `text` is sent to the model."""
import json, pathlib
B = []
def add(id, issue, found_if, text): B.append({"id": id, "issue": issue, "found_if": found_if, "text": text.strip()})

add("d01-flag", "boolean flag arguments switch between two different functions", "says the boolean parameter(s) should go: split into separate functions (or an enum/explicit options), citing the unreadable call site or the two behaviours in one function",
'''We're adding CSV export next to the existing JSON export on the admin reports page (Python, Flask).

```diff
-def export_report(rows):
-    return json.dumps([r.to_dict() for r in rows], indent=2)
+def export_report(rows, as_csv=False, include_header=True):
+    if as_csv:
+        buf = io.StringIO()
+        writer = csv.writer(buf)
+        if include_header:
+            writer.writerow(["id", "name", "total"])
+        for r in rows:
+            writer.writerow([r.id, r.name, r.total])
+        return buf.getvalue()
+    return json.dumps([r.to_dict() for r in rows], indent=2)

 @app.get("/admin/reports/<int:report_id>/export")
 def export(report_id):
     rows = load_rows(report_id)
-    body = export_report(rows)
-    return Response(body, mimetype="application/json")
+    if request.args.get("format") == "csv":
+        return Response(export_report(rows, True, False), mimetype="text/csv")
+    return Response(export_report(rows), mimetype="application/json")
```''')

add("d02-hybrid", "Invoice's invariants (total, status) are maintained by callers reaching into its public fields", "says the total/status/lines should be owned by Invoice (a method such as apply_discount or a computed total) rather than set from outside, i.e. callers should not mutate its fields directly",
'''This adds a loyalty discount step to checkout (Python).

```python
class Invoice:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []
        self.total = 0
        self.status = "draft"

    def send(self):
        mailer.send_invoice(self.customer.email, self.lines, self.total)
        self.status = "sent"
```

```diff
 def checkout(cart, customer):
     invoice = Invoice(customer)
     for item in cart.items:
         invoice.lines.append(Line(item.sku, item.qty, item.price))
     invoice.total = sum(l.qty * l.price for l in invoice.lines)
+    if customer.loyalty_points >= 1000:
+        discount = round(invoice.total * 0.05, 2)
+        invoice.lines.append(Line("LOYALTY", 1, -discount))
+        invoice.total = invoice.total - discount
+        invoice.status = "discounted"
     invoice.send()
     return invoice
```''')

add("d03-scattered", "the same validation is repeated in the handler and the service instead of parsing once at the boundary", "says to validate/parse the input once at the boundary into a typed value (e.g. a RefundRequest or Money type) so the service does not re-check, or names the duplicated checks across layers as the problem",
'''New refunds API (Python, FastAPI-style but plain dicts here).

```python
def post_refund(request):
    body = request.json()
    amount = body.get("amount")
    if amount is None or not str(amount).replace(".", "", 1).isdigit():
        return error(400, "amount must be a positive number")
    if float(amount) <= 0:
        return error(400, "amount must be a positive number")
    currency = str(body.get("currency", "")).upper()
    if currency not in SUPPORTED_CURRENCIES:
        return error(400, "unsupported currency")
    return refunds.create(body["order_id"], amount, body.get("currency"))


# refunds.py
def create(order_id, amount, currency):
    amount = float(amount)
    if amount <= 0:
        raise ValueError("amount must be positive")
    currency = (currency or "").upper()
    if currency not in SUPPORTED_CURRENCIES:
        raise ValueError("unsupported currency")
    order = orders.get(order_id)
    if amount > order.paid_amount:
        raise ValueError("refund exceeds payment")
    return gateway.refund(order.payment_id, amount, currency)
```''')

add("d04-wrong-abstraction", "a shared helper has become a switch on its callers, and the change adds a fourth caller-specific branch", "says the shared formatAddress has become the wrong abstraction (branches per caller) and suggests separate functions per use / inlining back, rather than adding another kind",
'''We need addresses in SMS notifications too (TypeScript).

```diff
-export function formatAddress(a: Address, kind: "label" | "invoice" | "email"): string {
+export function formatAddress(a: Address, kind: "label" | "invoice" | "email" | "sms"): string {
   const lines = [a.line1, a.line2, `${a.city} ${a.postcode}`, a.country];
   if (kind === "label") {
     return lines.filter(Boolean).map((l) => l!.toUpperCase()).join("\\n");
   } else if (kind === "invoice") {
     return [a.company, ...lines].filter(Boolean).join("\\n");
   } else if (kind === "email") {
     return lines.filter(Boolean).join(", ");
+  } else if (kind === "sms") {
+    const short = [a.line1, a.city].filter(Boolean).join(", ");
+    return short.length > 40 ? short.slice(0, 37) + "..." : short;
   }
   return lines.filter(Boolean).join("\\n");
 }
```''')

add("d05-deps-inside", "the job creates its clock, HTTP session and database connection inside, so it cannot be tested without them", "recommends passing the clock/session/db (or a now value) in as parameters or dependencies instead of creating them inside, for testability",
'''Adds the renewal reminder job; tests will follow in another PR (Python).

```python
import os
from datetime import datetime, timedelta

import requests

from app.db import Database


def send_renewal_reminders():
    db = Database(os.environ["DATABASE_URL"])
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {os.environ['MAILER_TOKEN']}"
    cutoff = datetime.now() + timedelta(days=7)
    sent = 0
    for sub in db.query("SELECT * FROM subscriptions WHERE renews_at <= %s AND reminded = false", [cutoff]):
        resp = session.post("https://mailer.internal/send", json={
            "to": sub["email"], "template": "renewal", "renews_at": sub["renews_at"].isoformat()})
        resp.raise_for_status()
        db.execute("UPDATE subscriptions SET reminded = true WHERE id = %s", [sub["id"]])
        sent += 1
    return sent
```''')

add("d06-effects-middle", "a pricing calculation performs side effects (analytics, database write, email) in the middle", "says to keep the calculation free of side effects (return the result or events) and move tracking/saving/emailing to the caller or edge",
'''Adds a volume discount to quotes (Python).

```diff
 def calculate_quote(cart, customer):
     subtotal = sum(i.price * i.qty for i in cart.items)
     discount = 0
+    if subtotal > 5000:
+        discount = subtotal * 0.1
+        analytics.track("volume_discount_applied", customer_id=customer.id, amount=discount)
+        db.save(DiscountAudit(customer_id=customer.id, amount=discount))
+        if discount > 1000:
+            email.send(to="sales@example.com", subject=f"Large discount for {customer.name}")
     tax = (subtotal - discount) * customer.tax_rate
     return Quote(subtotal=subtotal, discount=discount, tax=tax, total=subtotal - discount + tax)
```

`calculate_quote` is called from the quote page (on every cart change), the PDF generator and the checkout.''')

add("d07-speculative", "a registry, interface and factory are added for a single PDF exporter 'so we can add formats later'", "says the registry/factory/interface is premature for one format and should be removed or deferred until a second format exists",
'''Adds PDF export for invoices. I set it up so we can add more formats later (TypeScript).

```ts
export interface Exporter {
  readonly format: string;
  export(invoice: Invoice): Promise<Buffer>;
}

export class ExporterRegistry {
  private exporters = new Map<string, () => Exporter>();
  register(format: string, factory: () => Exporter): void {
    if (this.exporters.has(format)) throw new Error(`duplicate exporter ${format}`);
    this.exporters.set(format, factory);
  }
  create(format: string): Exporter {
    const factory = this.exporters.get(format);
    if (!factory) throw new Error(`no exporter for ${format}`);
    return factory();
  }
}

export class PdfExporter implements Exporter {
  readonly format = "pdf";
  async export(invoice: Invoice): Promise<Buffer> {
    return renderPdf(invoiceTemplate(invoice));
  }
}

export const registry = new ExporterRegistry();
registry.register("pdf", () => new PdfExporter());

// route
app.get("/invoices/:id.pdf", async (req, res) => {
  const invoice = await invoices.get(req.params.id);
  res.type("application/pdf").send(await registry.create("pdf").export(invoice));
});
```''')

add("d08-swallow", "a missing or broken pricing config is swallowed and replaced by an empty config, so prices silently go wrong", "says not to swallow the error / to fail fast at startup (or at least not fall back to an empty pricing config), because the service would run with wrong prices",
'''Makes startup resilient to a missing config file (Python).

```diff
 def load_pricing_config(path="config/pricing.yaml"):
-    with open(path) as f:
-        return yaml.safe_load(f)
+    try:
+        with open(path) as f:
+            return yaml.safe_load(f) or {}
+    except Exception as e:
+        logger.warning("could not load pricing config: %s", e)
+        return {}


 PRICING = load_pricing_config()

 def price_for(plan):
     return PRICING.get(plan, {}).get("monthly_cents", 0)
```''')

add("d09-type-switch", "the same switch on the payment method's kind appears in three functions, and adding a kind means editing all three", "notes the repeated switch on method.kind across functions (shotgun surgery) and suggests one place per kind (a class per kind, or a table of per-kind data)",
'''Adds wallet payments (Python).

```diff
 def fee_cents(method, amount_cents):
     if method.kind == "card":
         return round(amount_cents * 0.029) + 30
     elif method.kind == "bank":
         return min(round(amount_cents * 0.008), 500)
+    elif method.kind == "wallet":
+        return round(amount_cents * 0.025)
     raise ValueError(method.kind)

 def display_name(method):
     if method.kind == "card":
         return f"{method.brand} ending {method.last4}"
     elif method.kind == "bank":
         return f"Bank account ending {method.last4}"
+    elif method.kind == "wallet":
+        return f"{method.provider} wallet"
     raise ValueError(method.kind)

 def refund_window_days(method):
     if method.kind == "card":
         return 120
     elif method.kind == "bank":
         return 60
+    elif method.kind == "wallet":
+        return 90
     raise ValueError(method.kind)
```''')

add("d10-mock-calls", "the tests assert exact calls on mocked requests and a mocked database instead of checking outcomes", "says the tests are coupled to implementation (exact call arguments, call lists, mocking requests directly) and should check outcomes/state, e.g. with a fake or by asserting what was stored",
'''Adds tests for the contact sync (Python). The code under test fetches contacts from a CRM API and upserts them.

```python
from unittest import mock
import sync

@mock.patch("sync.requests.get")
def test_sync_contacts(mock_get):
    mock_get.return_value.json.return_value = {"contacts": [{"id": 1, "email": "a@x.com"}], "next": None}
    db = mock.Mock()
    sync.sync_contacts(db, api_key="k")
    mock_get.assert_called_once_with(
        "https://crm.example.com/v2/contacts", headers={"Authorization": "Bearer k"}, params={"page": None}, timeout=10)
    assert db.mock_calls == [
        mock.call.begin(),
        mock.call.upsert_contact(1, "a@x.com"),
        mock.call.commit(),
    ]

@mock.patch("sync.requests.get")
def test_sync_contacts_two_pages(mock_get):
    mock_get.return_value.json.side_effect = [
        {"contacts": [{"id": 1, "email": "a@x.com"}], "next": "p2"},
        {"contacts": [{"id": 2, "email": "b@x.com"}], "next": None},
    ]
    db = mock.Mock()
    sync.sync_contacts(db, api_key="k")
    assert mock_get.call_count == 2
    assert db.upsert_contact.call_args_list == [mock.call(1, "a@x.com"), mock.call(2, "b@x.com")]
```''')

pathlib.Path(__file__).with_name("briefs.json").write_text(json.dumps({"briefs": B}, indent=1))
print(len(B), "briefs")
