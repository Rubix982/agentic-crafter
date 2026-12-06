**Review: wallet payments**

**1. Wallet fees round inconsistently. Fix this before merging.** Python's `round()` rounds halves to the nearest even number. `amount_cents * 0.025` lands exactly on a half cent for 1 in every 40 amounts (any amount ≡ 20 mod 40). I ran it:

```
>>> [round(a * 0.025) for a in (100, 140, 180, 300)]
[2, 4, 4, 8]      # 2.5→2, 3.5→4, 4.5→4, 7.5→8
```

The existing code got away with this because card fees land on a half cent only once per 1,000 amounts, and bank fees never do. Wallet fees will hit it all the time. Use integer arithmetic with a stated rounding rule that matches what the processor bills. For round-half-up, that's `(amount_cents * 25 + 500) // 1000`, or `Decimal` with `ROUND_HALF_UP`. Card and bank use the same `round()`, but changing them changes existing fees, so do that as a separate change.

**2. Other `kind` switches will now fail in production.** This diff updates three switches. Any others (receipts, payouts, reporting, risk checks) will raise `ValueError("wallet")` the first time a customer pays with a wallet. Search for `.kind ==` before merging. Raising on an unknown kind is right, so keep it, but it only fails when the code runs. The cheapest guard is one test, parametrized over every kind, that calls every per-kind function.

**3. Structure: your call.** Every new kind means editing every function, and that's where switching on a type field costs most. If more kinds are coming (buy-now-pay-later, regional wallets), keep each kind's facts in one place. That could be a frozen dataclass per kind (rate, fixed fee, cap, refund days, display format) in a dict keyed by kind, or a class per kind. If wallets will be the last kind for a while, three stable switches don't justify that. Keep them, plus the test from point 2.

**4. Business rules to confirm.**
- Unlike card and bank, the wallet fee has no fixed part and no cap. Check that against the contract.
- Apple Pay and Google Pay are tokenized cards, so their fees and refund windows usually follow card rules. Other wallets set their own. A flat 90 days for every provider looks like a guess and may need to depend on `provider`.
- If `provider` is missing, `display_name` returns "None wallet". Check `provider` when the payment method is created, not when it's displayed.

**5. Tests.** The diff adds none. Add wallet cases for all three functions, including a half-cent amount like 100¢ with the fee you've agreed it should be.

Sources: Fowler, *Refactoring* (1st ed., pp. 66–68: one change spread across many places, and polymorphism being overkill for a few stable cases); Martin, *Clean Code* p. 97 (procedural code makes new types hard to add).