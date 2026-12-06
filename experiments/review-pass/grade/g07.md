I'd hold this until the three bugs are fixed, and I'd remove the registry until a second format actually exists.

**Bugs**

1. **An unknown id returns a 500.** If `invoices.get` returns `undefined`, `invoiceTemplate` crashes. It should return a 404.
2. **Async errors are lost on Express 4.** If the `async` handler throws, the error never reaches `next`. The request hangs and Node logs an unhandled rejection. Either catch the error and call `next(e)`, or confirm you're on Express 5.
3. **Nothing checks who is asking.** The route doesn't check that the caller is allowed to see this invoice, so anyone who can guess ids can download any customer's invoice. If middleware already handles this, ignore it. If not, it's the most serious problem here.

**Design**

1. **The extension point isn't used yet.** The route hardcodes `.pdf`, `"pdf"` and `application/pdf`, so adding CSV would still mean writing a new route. The interface, registry and factory add three concepts that do nothing today. They also swap a call the compiler checks for a string lookup: `create("pfd")` passes type-checking and only fails when a request comes in. Until a second format exists, I'd delete them:

```ts
app.get("/invoices/:id.pdf", async (req, res, next) => {
  try {
    const invoice = await invoices.get(req.params.id);
    if (!invoice) { res.sendStatus(404); return; }
    res.type("application/pdf").send(await renderPdf(invoiceTemplate(invoice)));
  } catch (e) { next(e); }
});
```

   Adding the abstraction when CSV arrives costs no more than adding it now, and CSV will show what it really needs.

2. **If a second format is definitely coming soon, make the registry do real work:**
   - Use one route, `/invoices/:id.:format`.
   - Add a `contentType` field to `Exporter`.
   - Register each exporter under its own `exporter.format`. Right now the format is written twice and nothing checks that the two match.
   - Return a 404 for an unknown format instead of throwing, which gives a 500.
   - Drop the factory and register an instance, since `PdfExporter` keeps no state.

3. **The registry is a global, filled in when the module is imported.** The route reads it directly, so tests can't swap in a fake renderer. The duplicate check even stops a test from re-registering `"pdf"`. Create the registry in `main` and pass it to whatever builds the router.

4. **There are no tests in the change.** Test over HTTP:
   - a valid request returns 200, `application/pdf`, and a body starting with `%PDF`
   - an unknown id returns 404
   - another customer's invoice returns 403

Sources: Fowler, "Yagni"; Beck on indirection in *Refactoring* ch. 2; *Clean Code* p. 157 and *Growing Object-Oriented Software* p. 54 on passing dependencies in.