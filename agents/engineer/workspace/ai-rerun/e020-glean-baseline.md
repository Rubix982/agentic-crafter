Both pages say what the cards claim. Here's the design.

# Enterprise AI search and assistant (Glean-style)

This is inferred from the public product pages, not from knowledge of how Glean built it.

```
 Sources (Drive, Slack, Jira, GitHub, CRM, … hundreds of connectors)
      │  per-source sync: full crawl, then change feeds; raw payloads kept
      ▼
 ┌──────────── one customer's dedicated environment (silo) ────────────┐
 │ Raw store → normaliser → permission records (users, groups, ACLs)   │
 │           → text index + vector index + people/project graph        │
 │ Query path: user → resolve user's groups → permission-filtered      │
 │   retrieval → model answers with citations → safe rendering         │
 │ Agents: tools that act in source systems as the user (OAuth)        │
 └─────────────────────────────────────────────────────────────────────┘
      ▲ shared control plane: onboarding, upgrades, fleet monitoring, billing
      ▲ shared or customer-chosen model providers and embedding capacity
```

## What the books changed or sharpened

1. **An empty listing must never mean "delete everything" (this changed my design).** I had planned periodic full re-syncs, where a document missing from the source's listing gets deleted from the index. In an SRE Workbook postmortem, a decommission retry got an empty machine list. The API treated empty as "no filter" and sent every machine in a satellite cluster to disk erase (p. 196). A connector whose API hiccups and returns an empty listing would wipe that source from a customer's index in the same way. Delete only on explicit delete events or a verified listing, and cap how many documents one sync may remove.
2. **Permission checks fail closed (added).** If the identity provider or group lookup is down, hide results rather than show them. Otherwise a flood against the identity service switches off access control (BSRS, p. 159). Better still, push group memberships into the environment and use the cached copy until a fresh one arrives, rather than timing out and allowing (BSRS, p. 201).
3. **Permission changes get their own, tighter freshness target.** A revoked document staying visible is a leak, while a new document appearing late is only slow. Write separate targets, using the book's form "X% of changes visible within Y" (SRE Workbook, pp. 251, 269).
4. **Restores must not bring deleted documents back.** "Make sure that your data recovery systems don't inadvertently allow you to restore data that's assumed to be destroyed" (BSRS, p. 209). That covers the index, the vectors and the caches.
5. **Keep the raw connector payloads.** A new embedding model or ranking change then means re-indexing from your own store, not re-crawling every source under its API rate limits (DDIA, p. 416).
6. **Crawl politely, and fresh changes first.** Give each source tenant its own queue, so one huge Drive doesn't starve a small Slack, and recrawl by each document's update history (System Design Interview, pdf pp. 141–145). New messages go ahead of the initial-onboarding backfill, which sits in its own queue (Builders' Library, "Avoiding insurmountable queue backlogs").
7. **Single-tenant only works with a shared control plane.** AWS says siloing each tenant is manageable at 20 tenants but hurts at a thousand (*Tenant Isolation Strategies*, pp. 6–7). So automate onboarding, put every customer on the same release (*SaaS Architecture Fundamentals*, pp. 12, 17), and run the first crawl as a trackable long-running operation (AIP-151).
8. **Shared model and embedding capacity still needs per-tenant limits (added).** Each customer's environment is separate, but model and embedding capacity are usually shared. One customer's 50-million-document onboarding mustn't stall everyone's answers. Use per-tenant quotas and usage telemetry tagged by tenant (Azure, noisy-neighbour antipattern).
9. **Retrieval is filtered by permissions in shared code.** Enforcement lives in the retrieval layer, not in each feature (OWASP LLM08; AWS isolation, p. 2).
10. **Every indexed document is untrusted text.** Any email or document can carry instructions to the model. Agent tools therefore act with the user's own OAuth scope, the source system authorizes each action, and write actions need user approval (OWASP LLM06). Answers render as safely encoded text (OWASP LLM05). Agent actions such as "create a Jira ticket" carry a request ID so a retry doesn't create two (DDIA, p. 517; added).
11. **Assistant uptime can't exceed the model provider's** (*Release It!*, `releaseit.dependency-uptime-ceiling`). Search keeps working when the model doesn't; that's dropping a feature, not a fallback mechanism, so it passes Amazon's rule.
12. **Measure connectors by background-work standards:** freshness, coverage and correctness, not request success rates (SRE Workbook, p. 24).
13. **Change index formats in two phases.** Across many customer environments, ship the reader for the new format first, then the writer (Builders' Library, rollback safety). Roll out in tenant waves with canaries.

## Still open
- **Bring-your-own model per customer, or one provider?** This sets the uptime ceiling, data-residency handling, and the cost model.
- **How to match one person across sources** (a Slack user, a Google user, a GitHub user). Permissions depend on it. `ddd.one-meaning-per-term` is the nearest card, but nothing covers the matching itself.
- **Re-sync deletion rules:** what counts as a verified listing, and what the per-run deletion cap is.

## Not covered by the cards
- **Measuring answer quality when your staff may not read customers' data.** This is the evaluation gap the skill already admits, made harder by privacy.
- **Ranking quality.**
- **Hallucination and grounding,** beyond "answer from retrieved sources with citations".

## Tally

Of my 19 points, 4 were confirmed, 13 sharpened, 1 changed (re-sync deletion), and 1 had no card (evaluation). The card index added 3 more. That clears the bar set in advance. Most of the value came from the operations and security books (SRE Workbook, BSRS), not from the new AI cards, which mostly confirmed what I'd already written.

Sources:
- [Glean connectors docs](https://docs.glean.com/connectors/connectors-power-glean)
- [Glean developer platform](https://developers.glean.com/docs)
- [Glean knowledge graph](https://www.glean.com/product/knowledge-graph)
- [Glean blog: enterprise search to enterprise context](https://www.glean.com/blog/from-enterprise-search-to-enterprise-context-what-ai-agents-actually-need)

Next is #2, the cloud AI coding agent. Carry on?