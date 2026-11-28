# E-021 · Glean-style design: what the 28 new AI cards add to E-020

Baseline: e020-glean-baseline.md (the answer given on 2026-11-28 at 282 cards).
Each of the 28 cards with prefixes applied, genai, azai, awsai, judged against that text.
I wrote both the baseline design and these cards; see Limits.

## Per card

| Card | Mark | Against which part of E-020 | What it adds |
|---|---|---|---|
| applied.eval-from-day-one | new point | not covered #1 | Assertions from real examples (3+ criteria), pairwise model judge with order swapped, yes/no labels, user feedback as labels |
| applied.hallucination-guardrails | new point | not covered #3 | 5–10% baseline factual inconsistency; empty retrieval -> "I don't know" in code, no model call; check in code that every cited source was retrieved |
| applied.pin-models | new point | — | Pin model versions; shadow pipeline before switching |
| applied.retrieval-baseline | confirm | diagram (text + vector index) | Hybrid already in the design; card gives the reason (names, acronyms, IDs) |
| applied.look-at-the-data | sharpen | not covered #1 | Says read real inputs and outputs daily, which the privacy constraint forbids; with awsai.derived-data the conflict is now carded on both sides |
| applied.hitl-and-risk | confirm | point 10 | Write actions already need user approval |
| applied.buy-generic-llm-features | skip | — | Skip when the product is the LLM feature itself |
| applied.api-or-self-host | sharpen | open question (own model per customer) | Self-host when confidential data may not leave the network; smallest adequate model |
| genai.model-gateway | sharpen | point 8 | The gateway is where per-customer limits, keys and metering live |
| genai.router | new point | — | Navigational queries ("Q3 planning doc") go straight to search results without a model call |
| genai.pii-before-external-api | sharpen | open question (own model per customer) | If a shared outside provider is used: detect and mask, with a reversible map |
| genai.guardrails-vs-streaming | new point | — | Streaming answers can show text before output checks finish |
| genai.cache-layers | new point | — | [inferred branch] a cached answer must be keyed by the user's permissions, or one user's answer reaches another; semantic cache of doubtful value |
| azai.gateway-costs-and-risks | sharpen | point 8 | The gateway is a single point of failure and sees every prompt, so it is in compliance scope |
| azai.chargeback-and-quota | sharpen | point 8 | Reserved capacity for steady load plus pay-as-you-go for bursts (e.g. onboarding crawls) |
| azai.conversation-ownership | new point | — | Check on every request that the user owns the conversation ID they send |
| azai.chat-state-and-recovery | new point | — (point 4 covers documents, not chats) | Decide where chat history lives and how it is recovered |
| azai.agents-as-code | new point | — | The service's own prompts and agent settings in source control, released through the pipeline |
| azai.agent-permission-boundaries | confirm | point 10 | Agents already act with the user's own scope |
| azai.private-model-traffic | new point | diagram (shared model providers outside the silo) | Prompts and retrieved documents only over private paths; one identity per component |
| awsai.handoff-with-context | skip | — | No human agents in this product |
| awsai.agent-runtime-limits | new point | — | Timeouts per tool and per run; maximum cost per agent run known in advance |
| awsai.derived-data | sharpen | point 4 | Embeddings are as sensitive as the text (recoverable from vectors), so encrypt them |
| awsai.platform-split | skip | — | One product team; applies to customers' internal platforms, not to this design |
| awsai.guardrail-scope | sharpen | point 10 | Every retrieved document here comes from shared drives, email and chat, so none counts as "verified"; input checks must cover retrieved text, at a cost |
| awsai.combined-access | new point | point 9 extended | Per-document permission filtering does not stop a user combining permitted sources into something they may not know |
| awsai.memory-contamination | new point | — | The people/project graph and any assistant memory can absorb a false fact; record where each fact came from |
| awsai.chunk-and-embed | sharpen | point 5 | Embedding model is hard to change (point 5 already keeps raw payloads for this); keep author, date, owner and confidentiality per chunk |

Tally: 13 new points, 9 sharpen, 3 confirm, 3 skip, 0 change (28).

## "Not covered" in E-020, now

1. Measuring answer quality when staff may not read customer data: **partly closed.** Methods now carded (applied.eval-from-day-one: assertions, pairwise judge, user feedback as labels). The privacy conflict is now named with sources on both sides (applied.look-at-the-data vs awsai.derived-data), not resolved.
2. Ranking quality: **still open.** applied.retrieval-baseline gives a baseline, not a way to measure ranking.
3. Hallucination and grounding beyond citations: **closed.** applied.hallucination-guardrails gives code checks on citations, a code path for empty retrieval, and a baseline rate.

Open questions in E-020: "own model per customer or one provider" gained three cards of branches (api-or-self-host, pii-before-external-api, private-model-traffic); identity matching across sources and re-sync deletion rules gained nothing.

## Two tensions the new cards raise inside this design

- If answers stream (genai.guardrails-vs-streaming), the citation check from applied.hallucination-guardrails runs after the user has seen the text. Choose: stream and retract, or verify then show. [my synthesis of the two cards]
- Checking every retrieved document with input guardrails (awsai.guardrail-scope) costs tokens on every query; the lens's way to save cost assumes verified sources this product does not have.

## Limits

- I wrote the baseline design and all 28 cards, and I had read the cards against the design in my head before writing the card's branch rule. The rule is a natural yes/no (does a "not covered" item close, does a decision change), not tuned to a count, but it is not a blind test.
- "New point" means absent from the E-020 answer text; some may have been among my 19 private brainstorm points that did not reach the answer.
- One design only. The other two E-020 designs (coding agent, clinical scribe) were not rerun.
