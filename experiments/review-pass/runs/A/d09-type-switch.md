**Review: add wallet payment method**

The working directory was empty, so I reviewed only the diff and couldn't search for other code that branches on payment kind. I also couldn't run Python here, so the rounding examples below are worked out by hand.

**Verdict:** The change is correct as far as it goes, and it follows the existing pattern. My concerns are about what might be missing and about the business rules, not about these lines.

**1. Other places that check payment kind (main risk)**
Each of these three functions ends with `raise ValueError(method.kind)`. That means any other `if method.kind == ...` chain that wasn't updated (receipts, tax, validation, serialization, analytics, chargebacks) will crash only when a real wallet payment reaches it. Before merging, search for `kind ==` and `.kind` across the codebase. Longer term, define each kind's rules in one place:

```python
@dataclass(frozen=True)
class KindPolicy:
    fee: Callable[[int], int]
    display: Callable[[Method], str]
    refund_days: int

POLICIES = {"card": ..., "bank": ..., "wallet": ...}
```

The other option is one class per payment method. Either way, adding a new kind becomes a change in one place, and missing pieces fail when the code loads instead of in production.

**2. Fee rules need sign-off**
Card has a 30¢ fixed fee and bank has a $5 cap. Wallet has neither. That may be right, but please confirm with whoever owns pricing. Wallet fees often depend on the provider (Apple Pay is backed by a card, PayPal has its own rates).

**3. Rounding (existing bug, now affects more payments)**
Python's `round()` uses banker's rounding: exact halves go to the nearest even number. 2.5% often lands exactly on .5, so a 100¢ wallet charge gives 2.5 → **2¢**, while 300¢ gives 7.5 → **8¢**. On top of that, float multiplication is imprecise. For money, use integer math or `Decimal` with `ROUND_HALF_UP`. Fix this separately if you like, but the wallet change makes it more noticeable.

**4. Display name**
- What does `method.provider` actually contain? If it's an ID like `apple_pay`, users will see "apple_pay wallet". Map it to a display label.
- "Apple Pay wallet" and "PayPal wallet" read awkwardly. Usually just the provider name works better.
- If `provider` can be `None`, this renders as "None wallet".

**5. Refund window**
Where does 90 come from? Card-backed wallets may follow card rules (120 days), and PayPal's limit is 180 days. If the provider's limit is longer than ours, that's fine. If it's shorter, refunds will fail after we've promised them.

**6. Tests**
The diff adds no tests. Add:
- wallet cases for each function, including a fee that lands exactly on .5¢
- a test that runs every known kind through every function that branches on kind, so a missing branch fails CI.

**7. Small points**
- Move the numbers (0.025, 90) into named constants or config.
- Optionally, replace the plain-string `kind` with an `Enum` to catch typos like `"walet"`.

I'd approve once the search for other kind checks is done and tests are added. Items 2 and 5 need a product decision, not just code review.