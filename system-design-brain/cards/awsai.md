# Enterprise AI cards from the AWS Well-Architected Generative AI Lens (web source)

Source, fetched 2026-11-28, saved in the skill's sources/ folder; cited by printed page (pdf page = printed page + 8); written for AWS, restated here without product names where the decision is general:
- doc aws-genai-lens: AWS, "Generative AI Lens - AWS Well-Architected Framework" (version of November 19, 2025), https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.pdf

### awsai.handoff-with-context
- phase: working
- ask: When the AI cannot finish a conversation, what triggers the handoff to a person, and what does that person receive so the customer does not start over?
- drives: Escalation triggers (low intent confidence, request type, customer preference); what is passed to the person (conversation history, customer context, a suggested next step); order of automation tiers; how escalation rates are measured.
- branches:
  - tiers -> structured intent handling for common, simple requests; a model for complex or ambiguous ones; a person as the last fallback, who sees the whole contact so far (pp. 40, 42).
  - trigger -> escalate when intent confidence falls below a set threshold, and route by complexity and by the customer's own preference (p. 42).
  - what to pass -> a task with customer context, conversation history and recommended actions, so the handoff still works when few people are available (p. 43).
  - if conversations move between channels -> keep conversation state across them, so a customer who starts by phone can continue by chat without repeating themselves (p. 42; see azai.chat-state-and-recovery).
  - measure and tune -> track automation rate, escalation patterns and satisfaction; A/B test escalation triggers (pp. 43–44).
  - rollout -> automate high-volume, low-complexity requests first (opening hours, order status, appointments), then add complexity (p. 44). See genai.guardrails-vs-streaming for escalation by key phrase or model, and applied.hitl-and-risk.
- skip when: [inferred] No person is available to take over, in which case say so to the user and offer an asynchronous route.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "Autonomous call center", section "Phase 3: Advanced automation and optimization", p. 43 (also pp. 40, 42, 44) [doc aws-genai-lens]
- evidence: "When human agent involvement is required, the system generates detailed tasks with customer context, conversation history, and recommended actions."

### awsai.agent-runtime-limits
- phase: operate
- ask: What is the longest an agent run may take, where is that limit enforced (each tool call, the whole run, waiting for the user), and what happens to a run that hits it?
- drives: Timeouts per tool call and per run; a maximum cost per run; event-driven tracking of long runs; cleanup and dead-letter handling for runs that time out; the error the user sees.
- branches:
  - set the limit from an estimate -> add up model response times, tool execution times and network latency; then the maximum cost of a run can be predicted from the stopping conditions (pp. 227–228).
  - if tools call outside systems that do slow work the agent cannot see -> put timeouts on those tools, sized for the slowest legitimate case (cold starts included) and rounded up; or run long work asynchronously and have it publish events, so stalled runs can be seen and stopped (p. 163).
  - also time out sessions waiting for user input, send timed-out runs to a dead-letter queue, clean up after them, and alert on repeated timeouts (p. 164).
  - when a tool returns an error or an empty result -> have the agent classify the response as actionable or not, then retry or fail gracefully; define a fallback when retrieval finds nothing (p. 161).
  - what the user sees -> a clear error with next steps they can take without the agent, and no internal details (p. 164).
  - this extends the "maximum number of iterations" stopping condition in llm.simplest-that-works; see llm.unbounded-consumption for cost as an attack.
- skip when: [inferred] Single model calls with no tool loop.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), best practice "GENCOST05-BP01 Create stopping conditions to control long-running workflows", p. 227 (also "GENREL03-BP02 Implement timeout mechanisms on agentic workflows", pp. 163–164; "GENREL03-BP01", p. 161) [doc aws-genai-lens]
- evidence: "Maximum costs for an agent's runtime can be predicted based on the implemented stopping conditions."

### awsai.derived-data
- phase: security
- ask: Are the things derived from sensitive data (embeddings, fine-tuned model weights, caches, logs of prompts) protected, isolated per tenant and cleaned like the data they came from?
- drives: Encryption and access control on vector stores; per-tenant isolation of fine-tuned models; what goes into inference logs; cleaning of training data; [inferred] deletion of derived copies when the source is deleted.
- branches:
  - embeddings -> encrypt them in the vector store; source text can be reverse-engineered from its vector representation (p. 36; see llm.retrieval-permissions for permission-aware stores).
  - fine-tuned weights -> encrypt them and isolate them per tenant, so one team's or customer's model cannot be reached by another (p. 36).
  - caches and logs -> encrypt cached results; log inference requests with metadata but without personal data for security and audit (pp. 36–37).
  - if you fine-tune on collected data -> clean it before training, in an isolated training environment; poisoning succeeds once the model has learned from the data, so the data layer is the place to stop it (p. 148).
  - [inferred] if a user or tenant asks for deletion -> the embeddings, cached answers and any model tuned on their data are copies too (see ddia.personal-data, saas.tenant-lifecycle).
- books differ: The lens's platform scenario logs inference requests with metadata but not personal data (p. 37). Applied LLMs (applied.look-at-the-data) asks the team to log model inputs and outputs and read samples daily. Reading real outputs means storing content; [inferred] one way to have both is content logs kept by the product team under access and retention rules, separate from the central audit log.
- skip when: [inferred] Public data only, single tenant, no fine-tuning.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "Multi-tenant generative AI platform", section "Data and model security", p. 36 (also p. 37; "GENSEC06-BP01 Implement data purification filters for model training workflows", p. 148) [doc aws-genai-lens]
- evidence: "This is critical to avoid the reverseengineering of sensitive source data from its vector representation."

### awsai.platform-split
- phase: boundaries
- ask: If a central team runs a shared AI platform for several product teams, which parts does it own (model access, guardrails, evaluation, quotas, cost tracking) and which stay with each product team (orchestration, data pipelines, data quality, drift monitoring)?
- drives: The platform's scope and interfaces; per-team rate limits, tokens and cost records; who owns data quality and drift; whether evaluation is a platform service with a promotion gate.
- branches:
  - federated split -> the platform offers common core services (a gateway to models from several providers, an agent runtime, guardrails, evaluation, logging and cost tracking), while orchestration and data pipelines can stay with product teams (p. 26).
  - tenants are product teams -> each has its own rate limits, API tokens and cost records, which gives chargeback (p. 34; see azai.chargeback-and-quota, saas.noisy-neighbour).
  - guardrails as a policy the gateway applies to every request, so enforcement is consistent across teams (p. 37).
  - the platform cannot own what it cannot see -> data quality belongs to the consuming applications or data producers, and so does monitoring for data or concept drift (p. 37).
  - evaluation as a platform service -> teams run a standard test suite in their pipeline, and a new model version is not promoted unless it passes; record model version, prompt hash, parameters and dataset for each evaluation run (p. 38; see applied.eval-from-day-one, applied.pin-models).
  - compare dora.internal-platform for internal platforms in general, and genai.model-gateway, azai.gateway-costs-and-risks for the gateway itself.
- skip when: [inferred] One product team, or fewer than a handful of AI features.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "Multi-tenant generative AI platform", section "Responsible AI and auditability", p. 37 (also pp. 26, 34, 38) [doc aws-genai-lens]
- evidence: "While the service provides these foundational controls, data quality is ownership of the consuming applications or data producers."

### awsai.guardrail-scope
- phase: security
- ask: Which parts of each prompt pass through the input guardrails: only the user's new input, or also retrieved documents, tool results and earlier turns?
- drives: Guardrail cost and latency per request; which content is marked trusted; how marked sections are delimited; the response format for guardrail checks.
- branches:
  - to cut cost -> mark only the content that needs checking (user input, the current turn, new or unverified content) and leave system prompts, verified search results and earlier turns unmarked (pp. 222–223).
  - delimit marked content with a tag that has a random suffix per request, so injected text cannot close the tag (p. 223).
  - track token use, latency and filtering effectiveness with and without selective marking (p. 223).
- books differ: The lens leaves "verified" search results and history unmarked to save cost (p. 223). OWASP (llm.tool-permissions) assumes any text the model reads, retrieved chunks included, can steer it. [inferred] Content that people outside the team can edit (shared drives, email, web pages, tickets) is not verified and should stay marked; what counts as verified is the decision.
- skip when: [inferred] No retrieved or tool content in prompts, or guardrail cost is negligible.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), best practice "GENCOST03-BP04 Annotate user input to enable cost-aware content filtering", p. 222 (also p. 223) [doc aws-genai-lens]
- evidence: "you can avoid unnecessary processing of system prompts, search results, and conversation history while maintaining essential safeguards"

### awsai.combined-access
- phase: security
- ask: Can a user who may read each source separately learn something through the assistant's synthesis that they are not allowed to know, such as sales figures plus headcount revealing a confidential plan?
- drives: Permission checks on combinations of sources, not only single sources; post-generation filtering; audit of cross-source answers; enforcing source-system permissions at answer time.
- branches:
  - baseline -> the assistant must never return what the user cannot read directly in the source system; check permissions at request time (p. 57; see llm.retrieval-permissions).
  - if sources are combined -> per-source permissions are not enough; add rules on combinations of sources, monitor queries that look for correlations, and filter answers that reveal a sensitive correlation even when each piece was permitted (pp. 56–57).
  - audit -> keep trails of which sources were combined in an answer, for security review and policy changes (p. 57).
  - scope -> set explicit categories the assistant will not answer, such as legal advice, financial projections and personnel decisions (p. 57; see genai.router).
- skip when: [inferred] One source, or sources with the same audience.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "SMB/DB knowledge worker co-pilot", section "LLM-specific security risks", p. 56 (also "Mitigation strategies and design implications", p. 57) [doc aws-genai-lens]
- evidence: "Traditional permission models don't account for inferential access control where authorized data combinations reveal unauthorized intelligence."

### awsai.memory-contamination
- phase: data
- ask: If the assistant keeps memory beyond one session (per user or shared across the organization), how is a false fact stopped from entering it, and how is it traced and removed once it has spread?
- drives: Memory tiers (session, user, organization); validation before shared memory accepts new information; reliability scores per source; provenance records; removal of contaminated entries and what was built on them.
- branches:
  - risk -> false or corrupted information spreads through session, user and organizational memory, and later knowledge built on it entrenches it; unlike a corrupted record, it shapes later analysis across the organization (pp. 56–57).
  - before shared memory accepts new information -> hold it in quarantine until validated, and score sources by reliability (p. 57).
  - provenance -> record where each remembered item came from, so a contamination source and everything downstream of it can be found (p. 57; compare ddia.source-of-truth for recomputing derived data).
  - also detect inconsistent information and falling confidence, and show users how reliable an answer's sources are (p. 57).
- skip when: [inferred] No memory beyond the current session.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "SMB/DB knowledge worker co-pilot", section "Mitigation strategies and design implications", p. 57 (also p. 56) [doc aws-genai-lens]
- evidence: "Assign reliability scores to different information sources and implement quarantine systems for new information requiring validation before organizational memory incorporation."

### awsai.chunk-and-embed
- phase: data
- ask: How will documents be split into chunks, which embedding model and vector size will index them, and which metadata travels with each chunk, given that changing the embedding model later means rebuilding the whole index?
- drives: Chunking strategy; embedding model and dimensions; metadata kept per chunk (author, date, owner, confidentiality); storage and processing cost; re-indexing plans.
- branches:
  - the cost figures below are the lens's own, given without how they were measured.
  - fixed-size chunks (the lens cites about 1000 tokens with 200 overlap) -> predictable cost and works across mixed formats, but can split related ideas (p. 55).
  - semantic chunks at headings and topic breaks -> better relevance for structured documents, at 30–50% higher processing cost and uneven chunk sizes (p. 55).
  - hierarchical chunks from summaries down to paragraphs -> answers at several levels of detail, at 200–400% more storage and harder retrieval logic (p. 55).
  - embedding model -> hard to change without rebuilding the vector database; higher dimensions cost more storage and processing, and how much accuracy a smaller size loses differs by model, so test candidate models and sizes on your own data (p. 56; "GENPERF04-BP02", p. 206).
  - keep metadata -> author, dates, owning department, confidentiality class and document relations decide relevance and let users judge how current and reliable an answer is (p. 54; see llm.retrieval-permissions).
  - see applied.retrieval-baseline for keyword search as the baseline next to embeddings.
- skip when: [inferred] A corpus small enough to fit in the prompt, or keyword search alone is enough.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), scenario "SMB/DB knowledge worker co-pilot", section "Embedding strategy considerations", p. 56 (also pp. 54–55; "GENPERF04-BP02 Optimize vector sizes for your use case", p. 206) [doc aws-genai-lens]
- evidence: "The embedding decision affects your system interactions and is difficult to change without complete vector database reconstruction."
