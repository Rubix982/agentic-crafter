# Review: Invoice PDF export

**Summary:** The PDF export itself works. The extensibility layer adds code without giving you any flexibility yet, and the route has some correctness and security gaps that matter more.

## Must fix

1. **No authorization check.** Anyone who is logged in (or anyone at all, depending on your middleware) can download any invoice by guessing or counting through IDs. Invoices hold billing data, so check that the invoice belongs to the requesting user or tenant before rendering it.

2. **Missing invoices aren't handled.** If `invoices.get` returns `null`/`undefined`, `invoiceTemplate` will probably throw and the user gets a 500. Return a 404 instead.

3. **Async errors (Express 4).** If you're on Express 4, a rejected promise in an `async` handler never reaches the error middleware, so the request hangs and you get an unhandled rejection. Wrap the handler or use `try/catch` plus `next(err)`. Express 5 handles this for you.

## Design

4. **The registry is speculative, and the route skips it.** The route hardcodes both `.pdf` in the path and `create("pdf")`. Adding a CSV exporter would still mean writing a new route and a new content type. So right now the registry is just a long way of writing `new PdfExporter()`. Two options:
   - **Simplify (my preference):** `exportInvoicePdf(invoice): Promise<Buffer>` and call it directly. Pull out an interface when a second format actually exists. Its real needs (streaming? options? per-format auth?) will shape the abstraction better than a guess now.
   - **Make it actually generic:** use `/invoices/:id.:format`, add `contentType` (and perhaps `fileExtension`) to `Exporter`, and turn an unknown format into a 404 rather than the generic `Error` the registry throws now, which becomes a 500.

5. **The format name is stored twice.** `register("pdf", …)` and `readonly format = "pdf"` can drift apart. Key the registry on `exporter.format`, or drop the property.

6. **Factories aren't needed.** `PdfExporter` is stateless, so registering instances is simpler than building a new object on every request.

7. **The module-level singleton runs registration as an import side effect.** That makes tests harder to isolate, and so does the duplicate-registration throw. Creating the registry at app setup and passing it in is easier to test.

## Smaller points

- **Missing `Content-Disposition` header.** Without it the browser has no filename to save the PDF under. Add `inline` or `attachment; filename="invoice-<number>.pdf"`.
- **Escaping:** if `invoiceTemplate` builds HTML, make sure customer-supplied fields (names, addresses, line items) are escaped.
- **Rendering cost:** PDF rendering can be CPU- or memory-heavy, especially if it's headless-browser based. Consider rate limiting, or caching since finalized invoices don't change.
- **No tests.** At minimum, cover: the route returns `application/pdf` for an owned invoice, 404 for a missing one, and 403/404 for someone else's.

**Verdict:** Fix 1–3 before merging. For the design, simplify now or make the route actually use the abstraction. The current version pays for flexibility it doesn't deliver.