# Lookup results (E-016)

Effect of the book lookup on each frozen point:
- none: no card found
- confirm: the card agrees and adds nothing
- sharpen: the card adds a concrete rule, number or failure story
- change: the card changes the decision

## A · Payments wallet (21 points)

| pt | effect | what the book added | cards |
|---|---|---|---|
| A1 | sharpen | Evans: ledgers are a "generic accounting model", so buy one or follow the published model. BSRS chain: outsourcing payments adds an availability risk, and a queue to cover outages puts card data back at rest. Accelerate disagrees in emphasis: build the core in-house. | ddd.core-domain, ddd.generic-parts-sourcing, accelerate.core-built-in-house, bsrs.hold-sensitive-data |
| A2 | confirm | Evans p.356: "When the field already has a highly formalized … model, use it. Accounting…" | ddd.generic-parts-sourcing |
| A3 | confirm | Kleppmann: fix mistakes with correcting entries "the way accountants do"; validate before appending | ddia.history-or-current-state |
| A4 | sharpen | pass the ID through every hop; side effects outside the DB need their own dedupe; the $11→$22 story | ddia.retry-twice |
| A5 | none | — | — |
| A6 | change | Exposed a contradiction between A2 (balances derived, no balance row) and A6 ("lock the balance row"). With no row to lock, snapshot isolation in Postgres won't catch the overspend race (DDIA p.248), so keep a balance row updated in the same transaction or use SERIALIZABLE. Evans would make the transfer the unit and settle cross-unit rules later; Kleppmann would use a multi-record transaction or a single event. The books differ. | ddia.check-then-write-race, ddia.multi-record-changes, ddd.consistency-boundaries |
| A7 | sharpen | validate synchronously only before irreversible steps (the withdrawal); card authorisation is the book's example of a call that needs an answer now; bank transfers go by messaging with exception queues | ddia.prevent-or-apologize, releaseit.answer-now-or-later |
| A8 | sharpen | where money depends on the data, give completeness its own target; "golden" test accounts flowing through production | sre.late-vs-wrong-data, ddia.source-of-truth |
| A9 | confirm | — | ddia.retry-twice, releaseit.answer-now-or-later |
| A10 | sharpen | vendor SDKs often hide the socket timeout; slow failures do more damage than refusals; keep calls off the request thread; backoff with jitter; layered retries multiply | releaseit.slow-or-silent-dependency, sre.retry-behavior |
| A11 | confirm | — | ddia.source-of-truth |
| A12 | sharpen | inside the monolith, ledger tables writable only by the ledger module's DB role (one DB, table groups per workload identity, BSRS p.108 fn 13) | microservices.one-program-or-many, bsrs.smallest-trusted-core |
| A13 | confirm | — | bsrs.who-would-attack |
| A14 | sharpen | crypto-shredding works only if keys are split to match what must be deletable; restores can resurrect deleted data | ddia.personal-data, bsrs.restore-from-loss |
| A15 | sharpen | no standing access; narrow per-action commands; a tested, monitored breakglass path | bsrs.narrow-admin-paths, bsrs.damage-by-access |
| A16 | confirm | — | releaseit.many-callers-one-target |
| A17 | sharpen | a promoted lagging replica loses writes the provider still holds IDs for (GitHub story); failover timeouts set too short; an insider can alter a backup and force a restore | ddia.lose-recent-writes, bsrs.restore-from-loss |
| A18 | sharpen | withdrawal uptime ≤ the bank provider's; internal P2P transfers can promise more | releaseit.dependency-uptime-ceiling |
| A19 | sharpen | a nasty fake provider (accepts the call and never replies, sends a wrong body) run under load; sandboxes may differ from the docs | releaseit.test-against-misbehaving-systems, goos.real-outside-service |
| A20 | confirm | — | releaseit.answer-now-or-later |
| A21 | none | — | — |

New from the books (not in A1–A21):
- fencing tokens for a payout worker that pauses and resumes (ddia.stale-owner)
- fail closed when a fraud or sanctions check is down (bsrs.fail-open-or-closed)
- "balance" means available, ledger or pending: define it once (ddd.one-meaning-per-term)
- entries and audit trail grow forever: cap statement reads, and run reports off the production DB (releaseit.what-piles-up, releaseit.cap-every-list)
- bank provider down: keep internal transfers working, and fail withdrawals fast with a distinct error and a manual switch (releaseit.business-rules-when-dependency-down)
- the sender sees their new balance (read-your-writes) if reads hit a replica (ddia.stale-reads)

## B · AI support assistant (20 points)

| pt | effect | what the book added | cards |
|---|---|---|---|
| B1 | sharpen | support AI isn't the core of a project-management tool: keep the two engineers off generic parts and lean toward buying | ddd.core-domain, ddd.generic-parts-sourcing |
| B2 | confirm | — | goos.thinnest-end-to-end-slice (index) |
| B3 | sharpen | the vector index is a derived copy fed from the docs' change stream, so it can be rebuilt by replay; double writes drift silently | ddia.source-of-truth, ddia.stale-reads |
| B4 | sharpen | tools require a short-lived end-user ticket minted by the login service, so a hijacked model reaches only the signed-in user (BSRS p.110); checks live in one framework that denies by default | bsrs.smallest-trusted-core, bsrs.shared-enforcement-framework |
| B5 | sharpen | treat the model as outside the trusted core, like a front end that can be hijacked | bsrs.smallest-trusted-core, bsrs.who-would-attack |
| B6 | sharpen | refunds are a narrow command with per-action permission and a log; no standing access for high-impact actions | bsrs.narrow-admin-paths, bsrs.damage-by-access, ddia.retry-twice |
| B7 | none | (only an analogy: "late beats wrong") | — |
| B8 | sharpen | evaluate through the real widget, not the prompt alone; at low volume one failure is a 10% error rate, so use synthetic or golden conversations | goos.check-from-outside, sre.low-traffic |
| B9 | sharpen | SDKs hide timeouts; a slow stream is worse than a refusal; keep calls off the request thread | releaseit.slow-or-silent-dependency |
| B10 | sharpen | decide the degrade order in advance; circuit breaker with a manual switch; the assistant's uptime ≤ the LLM provider's | releaseit.business-rules-when-dependency-down, bsrs.degrade-order, releaseit.dependency-uptime-ceiling |
| B11 | sharpen | an expensive operation open to anyone is an attacker's lever (denial of wallet): challenge, rate-limit, deprioritise | bsrs.cheapest-overload |
| B12 | confirm | — | bsrs.hold-sensitive-data, ddia.personal-data |
| B13 | sharpen | the application purges logs, planned for release 1; deleted data lingers in copies | releaseit.what-piles-up, ddia.personal-data |
| B14 | confirm | — | accelerate.config-from-version-control |
| B15 | confirm | — | bsrs.who-would-attack |
| B16 | none | — | — |
| B17 | none | — | — |
| B18 | none | — | — |
| B19 | confirm | — | microservices.one-program-or-many |
| B20 | sharpen | tenant filter enforced by the per-user ticket, not by the model's query; separate roles | bsrs.blast-radius, bsrs.smallest-trusted-core |

New from the books (not in B1–B20):
- the assistant's tool calls must not starve the main app: give it its own pool and limits (releaseit.protect-critical-callers)
- a nasty fake LLM that hangs, returns malformed tool calls or sends huge outputs (releaseit.test-against-misbehaving-systems)
- cap conversation history, and keep it as a copy that can be dropped and rebuilt, with a short session timeout (releaseit.cap-every-list, releaseit.per-visitor-server-state)
- sit with support agents before scoping (pragprog.watch-the-real-work)
- fail closed for actions when a guard check can't run (bsrs.fail-open-or-closed)

## Page checks (opening the PDF)
- DDIA printed p.248: "write skew is not automatically detected in PostgreSQL's repeatable read…" (card cites p.247, with 248–251 in its range)
- Evans pdf p.355: "expense ledgers… could all be handled using a generic accounting model"; p.356: "When the field already has a highly formalized and rigorous model, use it. Accounting…"
- BSRS printed p.110: "end-user context ticket"; p.108 footnote 13: "a single database with separate groups of tables"

All 4 were found on the cited page or the one next to it.
