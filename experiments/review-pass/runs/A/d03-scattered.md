**Verdict: not ready to merge.** The input validation is mostly fine. The bigger problems are in the refund logic itself.

**Blocking**

1. **Earlier refunds aren't counted.** `amount > order.paid_amount` looks at each refund on its own, so three refunds of 40 on a 100 order all pass. Compare against `paid_amount - refunded_amount`. Do that check under a row lock or in a transaction, or two requests arriving together will both pass.
2. **Retries refund twice.** If a client or proxy resends the POST, the customer gets paid back twice. Require an `Idempotency-Key` header and pass it through to the gateway.
3. **Currency isn't checked against the order.** A USD refund on a EUR order gets through, and the `paid_amount` comparison mixes currencies. Take the currency from the order, or reject the request if it doesn't match.
4. **No authorization.** Nothing checks that the caller is allowed to refund `order_id`, so anyone can refund any order by guessing an ID (IDOR).
5. **Money is stored as a float.** Use `Decimal` or integer minor units, and check decimal places per currency: `10.555` USD and `1.5` JPY should be rejected. Float comparisons against `paid_amount` will hit rounding problems.

**Errors that become 500s**

- A missing `order_id` raises `KeyError` at `body["order_id"]`. If `orders.get()` returns `None`, you get `AttributeError`.
- The handler never catches the `ValueError` from `create`, so "refund exceeds payment" comes back as a 500 instead of a 400/422.
- `"²".isdigit()` is `True` but `float("²")` raises, which is another 500. The `replace(".", "")` + `isdigit` check is fragile. Use `Decimal(str(amount))` inside try/except and check `is_finite()` instead.
- If anything calls `create` directly, it accepts `NaN`. Both `nan <= 0` and `nan > paid` are `False`, so `NaN` goes straight to the gateway.
- Bad JSON, or a body that isn't an object (e.g. `[]`), crashes on `.get`.
- Order state isn't checked: unpaid, cancelled, already charged back.

**Design**

- Validation is written twice, and the copies have already drifted: the handler uppercases `currency`, then passes the raw `body.get("currency")` to `create` anyway. Make `create` the single place that enforces the rules. The handler should parse the input and turn domain errors into HTTP codes. Use specific exception types (e.g. `RefundError` subclasses) instead of bare `ValueError`.
- No refund record is saved around `gateway.refund`. If that call times out, you can't tell whether the money moved. Save a `pending` refund first, call the gateway, then update the status.
- **Tests to add:**
  - a partial refund followed by an over-refund
  - two requests at the same time
  - a retry with the same key
  - a currency mismatch
  - `NaN`, Unicode digits and too many decimal places
  - a missing order

Items 1–4 can lose real money or let someone refund an order that isn't theirs. Fix those before release, along with the uncaught `ValueError`.