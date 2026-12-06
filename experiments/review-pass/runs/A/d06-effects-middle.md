**Verdict: Request changes.** The discount math is fine. The problem is that the side effects are in a function that runs over and over.

**Blocking**

1. **Side effects in a function that runs repeatedly.** `calculate_quote` runs on every cart change, every PDF render and at checkout. So for one order over 5,000:
   - `volume_discount_applied` fires many times, including for carts that never become orders. The analytics numbers will be inflated and useless.
   - `DiscountAudit` gets a new row every time the quote is recalculated. The audit table will record discounts that were never actually given, and an audit log is exactly where that can't happen.
   - Sales gets an email every time a customer with a cart over 10,000 changes a quantity or downloads a PDF. Expect complaints, and an inbox filter that hides the emails, within a week.

2. **Reliability and speed.** Calculating a quote now makes synchronous calls to the DB, analytics and the mail server. If the mail server is slow, the quote page is slow. If any of these calls throws, the quote page, the PDF and **checkout** all fail. Losing a sale because an internal notification failed is a bad trade.

**Fix:** Keep `calculate_quote` pure. Have it only return the discount, maybe with a reason or flag on `Quote`. Do the audit, analytics and email once, at the point where the discount is actually committed: when the order is placed, either inside the order transaction or through an outbox/queue. Make that step idempotent per order ID and send the email asynchronously. If product wants a "discount shown" metric, emit it separately from the quote page handler and deduplicate it per cart.

**Should fix**

3. **Money stored as float.** `subtotal * 0.1` produces float rounding errors, and these flow into tax and total. Use `Decimal` with explicit rounding (`quantize`, using whatever rounding mode finance specifies). Round the discount *before* calculating tax so the page, PDF and checkout all show the same cents.
4. **Hard-coded numbers.** `5000`, `0.1` and `1000` should be named constants or config. Also confirm two things: should the check be `>` or `>=` 5000, and in which currency? A threshold with no currency is wrong for customers paying in other currencies.
5. **How it combines with other discounts.** The new code sets `discount =` outright. If other discounts exist now or get added later, this will silently overwrite them or stack with them. Decide the rule now.

**Minor**

6. Putting `customer.name` in the email subject sends personal data to a shared inbox. Use the customer or order ID plus a link instead.
7. The function now needs three mocks to test. Keeping it pure fixes this too.
8. Missing tests: subtotal of exactly 5000 and 5000.01, discount of exactly 1000, rounding of discount and tax, and an integration test that checkout writes exactly one audit row.