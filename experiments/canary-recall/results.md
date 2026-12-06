# R-193 · Recall scored against the sources (2026-12-06)

Recall in `memory.md` was frozen (`frozen.sha256`, pushed in bcdcadd) before any source was opened. Sources: The Site Reliability Workbook, Building Secure and Reliable Systems and Release It! (first edition) from the local library, searched in full for dark launches, shadow traffic, teeing, irreversible changes, feature flags, internal users and payments; and three public write-ups fetched with plain curl: Hodgson, "Feature Toggles (aka Feature Flags)"; GitHub, "Move Fast and Fix Things" (2015); Stripe, "Online migrations at scale" (2017).

| claim | verdict | where |
|---|---|---|
| CR1 synthetic load on billing can charge real cards | supported | SRE Workbook p. 351 (already a card) |
| CR2 dark launch: compute on real requests, compare, do not act; shadow ledger, sandbox calls | partly | compare and return only the old result: GitHub (Scientist); a shadow ledger or sandboxed outbound calls: in no source |
| CR3 money cannot be rolled back, only compensated | not in the sources | |
| CR4 internal users before customers | supported | Hodgson: turn the feature on "for internal users" in production |
| CR5 flags give the slice and the off switch; sticky per user | supported | Hodgson (cohorts that "consistently experience a feature", ops toggles flipped without a release); SRE Workbook p. 338 (flags separate feature launches from binary releases); BSRS (flags isolate changes) |
| CR6 idempotency keys valid across old and new code | not in the sources | |
| CR7 production probes with real cards, or test mode | not in the sources | |
| CR8 email: internal recipients first, rate limits | not in the sources | |
| CR9 parallel run, one result used | supported | GitHub (Scientist); Stripe used Scientist to compare reads |

**Score.** 4 of 9 supported, 1 partly, 4 in none of the sources. The three books name the danger and flags but give no recipe for releasing a change to a path with outside effects; the recipe on the new card comes from the public write-ups, and the money-specific steps (compare what would be sent instead of sending, compensation as rollback, idempotency across versions) are marked [inferred].

**Card.** `sre.canary-side-effects` (system-design-brain/cards/sre.md); its quote checked in the saved copy by `audit.py` (433 of 433 cards found).
