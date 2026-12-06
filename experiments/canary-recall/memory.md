# Recall before reading: canarying a path that acts on the outside world (R-193, T-007)

Written 2026-12-06 before opening any source for this question. Claims the card author (Claude) believes the books say or that practice holds; each is checked after reading.

- CR1. Synthetic load or copied traffic on a payment path can charge real cards; skipping those paths leaves them untested (SRE Workbook, canarying chapter; already a card).
- CR2. A dark launch (shadow mode) runs the new code on real requests but discards its effects: compute, compare with the old path, do not act. For payments, its writes go to a separate shadow ledger, and outbound calls go nowhere or to a sandbox.
- CR3. Moving money cannot be rolled back, only compensated (a refund is a new action, with fees and customer-visible effects), so a canary on a money path must be smaller and slower, with the rollback plan written as a compensation plan.
- CR4. A real-user canary on a side-effecting path should start with internal users (staff, test accounts with real cards, "dogfooding") before any customer.
- CR5. Feature flags give the per-user slice and the kill switch; the flag decision must be sticky per user so one user's operation is not split across old and new paths.
- CR6. Idempotency keys must work across old and new code during the canary, so a retry that lands on the other version does not repeat the effect.
- CR7. Synthetic probes in production on a payment path use real but controlled transactions (small amounts on a company card, then refunded) or the provider's test mode, accepting that test mode is not production behaviour.
- CR8. For email, a canary cannot unsend; restrict the canary to internal recipients or a suppression list first, and rate-limit.
- CR9. Comparing old and new outputs on the same inputs (a parallel run) is a known pattern, with only one version's result used.
