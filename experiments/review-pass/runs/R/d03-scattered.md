**Review: refunds endpoint.** I wouldn't merge this yet. The first two problems can pay out real money.

**1. The refund currency is never compared with the order's currency.** `create` checks `amount > order.paid_amount` but ignores what currency that amount is in. Take an order paid as 10,000 JPY (about $67). A request for "10000 USD" passes the check and refunds $10,000. Either refund in `order.currency` and drop the field from the request, or reject a mismatch.

**2. Nothing tracks how much has already been refunded.** Three requests for 60% of the order each pass the check. Two requests sent at the same moment can both pass even after you add a running total. A client that retries after a timeout refunds twice. To fix this:
- Record the refund and compare `refunded_so_far + amount` with `paid_amount` inside one transaction, holding a lock on the order row.
- Require an idempotency key.
- Write the refund record before calling the gateway, so a crash leaves a record you can reconcile.

**3. No authorization.** Nothing shown checks that the caller is allowed to refund this order. If middleware handles it, say so in the PR.

**4. Money is stored as `float`.** It should be `Decimal`, and the number of decimal places should be checked against the currency's minor unit. Right now "0.001" is accepted, and rounding errors leak into comparisons: in Python, `0.1 + 0.2 > 0.3` is `True`.

**5. Several bad inputs crash with a 500 instead of returning a 4xx:**
- a missing `order_id` raises `KeyError`;
- an unknown order raises `AttributeError` on `None`, assuming `orders.get` returns `None` for a missing order;
- a JSON body that isn't an object fails on `.get`;
- every `ValueError` raised by `create` is uncaught, including the over-refund case;
- `"²"` passes the `isdigit()` check, and then `float("²")` raises `ValueError`.

**6. Input is validated twice, by different rules.** The handler validates its own uppercased copy of the currency but passes the raw `body.get("currency")` and the unparsed `amount` on. `create` then parses both again. Parse once in the handler into something like `RefundRequest(order_id: str, amount: Decimal, currency: str)` and have `create` accept only that. Then the rules can't drift apart, and the service sees only valid values. Inside `create`, keep only the business rules: order exists, currency matches, total stays within what was paid. Raise specific exceptions for these (`OrderNotFound`, `CurrencyMismatch`, `RefundExceedsPayment`) and turn them into 404/409/422 in the handler.

**7. Gateway handling:**
- The handler returns the gateway's raw response to the client. Map it to your own response shape.
- Gateway timeouts and declines aren't handled. Decide whether a timeout leaves the refund "pending" or retries under the same idempotency key.

**8. Tests.** None are shown. They should cover partial refunds that add up to the paid amount, the cross-currency case, retries with the same key, and two refunds at once. `orders` and `gateway` are module globals. Pass them into `create` so tests can use in-memory fakes that record refunds, rather than mocks that check exact calls.

I checked the `"²"` and float lines in the Python interpreter. The other points come from reading the code.

*Sources: King, "Parse, don't validate"; Wlaschin, "Against Railway-Oriented Programming"; Clean Code p. 157.*