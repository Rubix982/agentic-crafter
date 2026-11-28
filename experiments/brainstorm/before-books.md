# Brainstorm before opening any book material (frozen)

## A · Payments wallet
A1. Build or partner first: holding customer funds needs an e-money licence or a partner bank / banking-as-a-service provider; that decision shapes everything else.
A2. Double-entry ledger as the source of truth: every movement is a transaction whose entries sum to zero; balances are derived from entries, never edited in place.
A3. Entries are append-only; mistakes are fixed with reversing entries, which gives the audit trail for free.
A4. Every money-moving request carries a client-generated idempotency key stored under a unique constraint, so retries never move money twice.
A5. Amounts in integer minor units (cents); one currency at launch; no floats.
A6. No overdraft under concurrency: lock the sender's balance row or use a conditional update; lock accounts in a fixed order to avoid deadlocks.
A7. Card top-ups and bank withdrawals are state machines (pending → settled / failed / reversed); don't make money spendable before the funds are confirmed, or cap the risk if you do.
A8. Daily reconciliation of the ledger against processor and bank reports, with alerts on any mismatch.
A9. Provider webhooks: verify signatures, dedupe, handle out-of-order events, and poll as a fallback.
A10. A timeout on a provider call means "unknown", not "failed": query the status before retrying.
A11. Transactional outbox, so the ledger write and the events it triggers (notifications, analytics) can't disagree.
A12. One Postgres database and one well-modularised service for 8 engineers; no microservices.
A13. Fraud: velocity limits, low limits for new accounts, device signals, tiered limits by verification level.
A14. KYC/AML: identity checks, sanctions screening, transaction monitoring, multi-year record retention (in tension with deletion requests).
A15. Nobody can move money by hand in production without a second person approving; every admin action is logged; secrets are managed.
A16. Sizing: 200k users is small (tens of transfers a second at peak), but hot accounts such as a fee or float account become lock contention points.
A17. Point-in-time recovery and a synchronous replica, since losing a confirmed transfer is unacceptable; restores are tested.
A18. SLOs on transfer success and latency; alert on transactions stuck in pending.
A19. Property tests that the ledger always balances; fault-injection tests against provider sandboxes.
A20. Notifications stay out of the money path (driven by the outbox).
A21. Timestamps in UTC plus a business date for statements and bank cut-offs.

## B · AI support assistant
B1. Build or buy: hosted support-AI products may cover docs Q&A; custom work is justified mainly by account data and actions.
B2. Stage the scope: docs Q&A first, then read-only account data, then actions; human handoff from day one.
B3. Retrieval over docs: chunking, embeddings, re-indexing when docs change; answers link their sources.
B4. Account data through tool calls scoped to the signed-in user's workspace; authorisation enforced in the tool layer, never in the prompt.
B5. Prompt injection: text in docs, account data or the user's message can steer the model, so model output never authorises an action by itself.
B6. Refund guardrails enforced server-side: at most $50, once per invoice, a per-customer rate limit, an idempotency key, explicit user confirmation, an audit log.
B7. Hallucination: answer only from retrieved sources, otherwise say so and hand off.
B8. An evaluation set of real questions with expected answers, run on every prompt or model change.
B9. Stream responses, time out LLM calls, and fall back to "contact support" when the API is slow.
B10. Provider outage or rate limits: degrade to docs search or a human.
B11. Cost control: a per-conversation token budget, caching, a cheaper model for routing, spend monitoring.
B12. Privacy: customer data sent to the LLM vendor needs a DPA, no training on it, short vendor retention, minimal personal data, and a per-customer opt-out.
B13. Conversation logs for quality review, balanced against privacy: retention limits and redaction.
B14. Prompts and model versions treated as versioned config, with rollback.
B15. Abuse: jailbreak attempts aimed at free refunds; per-user rate limits.
B16. Handoff passes the conversation into the existing helpdesk.
B17. Feedback buttons and a weekly review of failures.
B18. Non-determinism: tests grade answers rather than matching text.
B19. Two engineers, six weeks: one module in the existing app, no fine-tuning, pgvector or a hosted vector store.
B20. Tenant isolation in retrieval: account data from one customer never appears in another's answers.
