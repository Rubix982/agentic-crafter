# LLM feature cards (web sources)

Sources, fetched 2026-11-28, saved in the skill's sources/ folder; cited by entry and section, no page numbers:
- doc llm-owasp-01 … llm-owasp-10: OWASP Top 10 for LLM Applications 2025, entries LLM01, 02, 05, 06, 07, 08, 10, from https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/tree/main/2_0_vulns
- doc llm-anthropic-agents: Anthropic, "Building effective agents" (Erik S. and Barry Zhang, published 2024-12-19, page since updated), https://www.anthropic.com/engineering/building-effective-agents
- doc mcp-owasp: OWASP MCP Security Cheat Sheet (fetched 2026-12-05); doc mcp-spec-security: Model Context Protocol documentation, "Security Best Practices", version 2026-07-28 (the specification's "latest" URL redirects there; fetched 2026-12-05). Added R-180.
- doc agent-owasp: OWASP AI Agent Security Cheat Sheet (fetched 2026-12-05), cited by section. Added R-182.
- doc rag-owasp: OWASP RAG Security Cheat Sheet (fetched 2026-12-05), cited by section. Added R-183.
- doc pd-gemini: Google, Gemini API Additional Terms of Service (https://ai.google.dev/gemini-api/terms, which redirected to https://aistudio.google.com/docs/terms); doc pd-openai: OpenAI, "Data controls in the OpenAI platform" (https://platform.openai.com/docs/guides/your-data, redirected to developers.openai.com); doc pd-anthropic: Anthropic Privacy Center, "How long do you store my organization's data?" (dated 1 July 2026); doc pd-anthropic-terms: Anthropic, Commercial Terms of Service (effective 17 June 2025). All fetched 2026-12-05. Added R-186.

### llm.simplest-that-works
- phase: scale-and-stakes
- ask: Does this feature need an agent (the model decides its own steps in a loop), a fixed workflow of model calls, or one well-prompted call with retrieval and examples?
- drives: Cost and latency per request; predictability; how much testing and guardrailing is needed; whether a framework is used.
- branches:
  - start with the simplest option -> a single call with retrieval and in-context examples is usually enough; agentic systems trade latency and cost for better task performance, so add steps only when they measurably improve outcomes ("When (and when not) to use agents", "Combining and customizing these patterns").
  - if the task is well defined -> a workflow (chained, routed or parallel calls on a fixed path) gives predictability and consistency ("When (and when not) to use agents").
  - if the number of steps cannot be predicted and the path cannot be hard-coded -> an agent fits, at higher cost and with compounding errors; test extensively in a sandbox, add guardrails and stopping conditions such as a maximum number of iterations, and have it check real results from tools at each step, pausing for a human at checkpoints ("Agents").
  - if reaching for a framework -> it can hide the underlying prompts and responses and invite needless complexity; start with the model API directly, and if you use one, understand its code ("When and how to use frameworks").
  - in every case -> measure performance with evaluations and iterate ("Summary").
- skip when: [inferred] No model is involved.
- story: Anthropic names customer support as a natural fit for agents: conversation plus tools for customer data and actions such as refunds, with success measured by resolutions; some companies charge only for successful resolutions ("Appendix 1: Agents in practice", "A. Customer support").
- source: Anthropic, "Building effective agents" (December 2024), section "When (and when not) to use agents" (also "Agents", "When and how to use frameworks", "Summary") [doc llm-anthropic-agents]
- evidence: "For many applications, however, optimizing single LLM calls with retrieval and in-context examples is usually enough."

### llm.tool-permissions
- phase: security
- ask: Assuming any text the model reads (user messages, documents, emails, web pages, retrieved chunks) can steer it, what is the worst the model can do with the tools and permissions it has, and who authorizes each action?
- drives: Which tools exist; how narrow each one is; whose identity and permissions a tool runs with; where authorization is checked; which actions need human approval.
- branches:
  - premise -> OWASP finds it unclear whether any fool-proof prevention for prompt injection exists, and notes retrieval and fine-tuning do not fully mitigate it; design for limiting the damage (LLM01, "Description", "Prevention and Mitigation Strategies").
  - minimize what the model can reach -> offer only the tools needed, only the functions needed in each (read mail, not send or delete), and no open-ended tools such as "run a shell command" or "fetch any URL" (LLM06, mitigations 1–3).
  - narrow permissions -> a tool's own database identity gets only what it needs, such as read access to one table; give the application its own API tokens and handle privileged calls in code, not through the model (LLM06 mitigation 4; LLM01 mitigation 4).
  - act as the user -> run actions on downstream systems in the requesting user's context with minimal scope, for example via that user's OAuth grant (LLM06 mitigation 5).
  - authorize outside the model -> downstream systems check every request against policy instead of trusting the model's judgement ("complete mediation"), and high-impact actions need human approval (LLM06 mitigations 6–7; LLM01 mitigation 5).
  - if an action needs a person's approval -> enforce it in the component that executes the action, outside the agent's context: a "user confirmed" flag is not enough; check that the approval belongs to the current actor and the exact tool call, is still valid and has not been used, consume it in one atomic step just before execution, ask again if the target or parameters change, and fail closed for unknown tools (agent-owasp, "Tool Authorization Middleware").
  - if people are asked to approve many actions -> expect approval to become a habit (OWASP cites Anthropic's report that Claude Code users approve 93% of permission prompts); for coding agents, a pre-execution hook outside the agent can allow, block or escalate each pending action, judging the action itself rather than the agent's description of it (agent-owasp, "Coding Agents: Pre-Execution Hooks").
  - also -> mark external content as untrusted, rate-limit actions, log what tools do, and test by treating the model as an untrusted user (LLM01 mitigations 6–7; LLM06 "Log and monitor", "rate-limiting"). Compare bsrs.smallest-trusted-core, bsrs.damage-by-access.
- books differ: The AWS Generative AI Lens, to save cost, runs input guardrails only on user input and new or unverified content, leaving "verified" search results and earlier turns unchecked (awsai.guardrail-scope). This card assumes any retrieved text can steer the model; what counts as verified is the decision.
- skip when: [inferred] The model has no tools and its output is only shown to the user who asked.
- source: OWASP Top 10 for LLM Applications 2025, LLM06 "Excessive Agency", section "Prevention and Mitigation Strategies" (also LLM01 "Prompt Injection") [doc llm-owasp-06]
- evidence: "Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed or not."

### llm.mcp-servers
- phase: security
- ask: If the product or its agent connects to tools through MCP servers (your own, or third-party ones from a registry), what can each server do and with which credentials, are its tool definitions reviewed and pinned, does it accept only tokens issued for it, and does a person approve consequential calls?
- drives: An allow-list of MCP servers and pinned versions; per-server, narrowly scoped, short-lived credentials; a review-and-hash step for tool definitions; sandboxing for local servers; confirmation prompts showing full arguments; read-only enforced at the data source.
- branches:
  - if a server will be connected -> treat every tool description, parameter schema and return value as possible injection: tool poisoning hides instructions there, a rug pull changes definitions after approval, and one server's descriptions can steer how the agent uses another server's tools, since the model sees all of them at once (mcp-owasp).
  - if a tool definition is approved -> pin it with a hash of the complete definition, including input and output schemas and annotations, and require review when it changes; annotations such as readOnlyHint are hints, not enforcement (mcp-owasp).
  - if a server needs credentials -> give it its own scoped, short-lived credentials, never shared across servers; request narrow scopes (read-only mail rather than full access) and enforce read-only at the data source with a read-only role, not by filtering the queries the model sends (mcp-owasp).
  - if you build a server that receives OAuth tokens -> it must not accept tokens that were not issued for it, and must not pass the client's token through to downstream APIs; the authorization specification forbids token passthrough (mcp-spec-security).
  - if you design a server's scopes -> start with a minimal set and ask for more with a targeted challenge when a privileged operation is first attempted; publishing every scope, or wildcard scopes such as "*" or "full-access", are listed as common mistakes (mcp-spec-security).
  - if a server runs on the user's machine -> run it sandboxed, with file system access only to the directories it needs and no network unless needed; a client offering one-click local setup must show the exact command, untruncated, and get explicit approval first (mcp-owasp; mcp-spec-security).
  - if a tool call is destructive, financial or shares data -> require explicit confirmation showing the full parameters, never auto-approve, and make sure the model's output cannot bypass the confirmation screen (mcp-owasp; llm.tool-permissions).
  - if MCP clients fetch URLs during OAuth metadata discovery -> a malicious server can point them at internal addresses or cloud metadata endpoints; treat those URLs as untrusted (mcp-spec-security; pay.sending-webhooks for the same SSRF checks on outgoing calls).
- skip when: [inferred] The model has no tools, or only tools you wrote and call in-process; the permission questions in llm.tool-permissions still apply.
- story: OWASP's cheat sheet cites an advisory (CVE-2026-61788) in which a read-only mode that inspected each query let writes through, and the setting's enforcement at the database never ran; hence enforcing read-only at the data source and checking that writes are really rejected (mcp-owasp).
- source: OWASP MCP Security Cheat Sheet [doc mcp-owasp]
- evidence: "Pin reviewed tool definitions using cryptographic hashes and require review when they change."

### llm.provider-data-use
- phase: data
- ask: When prompts, files and outputs, often containing users' personal data, go to a model provider, does the provider train on them, how long does it keep them, who may read them, and which tier, region or agreement changes that?
- drives: Provider and tier (free or paid); whether personal data may be sent at all; the processor list and privacy notice; zero-data-retention or other contract terms; which features store data beyond the default window.
- branches:
  - if you use Google's Gemini API or AI Studio free of charge -> Google uses the content and the responses to provide, improve and develop its products, and human reviewers may read them; its terms say not to submit sensitive, confidential or personal information to these unpaid services (pd-gemini).
  - if your users are in the EEA, Switzerland or the UK -> Google's terms allow only paid services when making API clients available to users there, and apply the paid-service data terms to all its services for people located there (pd-gemini).
  - if you pay for the Gemini API -> Google does not use prompts or responses to improve its products, processes them under its data processing addendum, and logs them for a limited period only to detect policy violations and for legal or regulatory disclosures (pd-gemini).
  - if you use the OpenAI API -> since 1 March 2023 data sent to the API is not used to train or improve models unless you opt in; abuse-monitoring logs, which may contain prompts and responses, are kept for up to 30 days by default; Zero Data Retention and Modified Abuse Monitoring need OpenAI's prior approval (pd-openai).
  - if you use the Anthropic API -> its commercial terms say Anthropic may not train models on customer content from the services; its privacy centre says API inputs and outputs are deleted within 30 days, except for features with longer retention under your control (such as the Files API), a zero-data-retention agreement, usage-policy enforcement (flagged content kept up to 2 years, classification scores up to 7 years) or legal requirements (pd-anthropic-terms; pd-anthropic).
  - in every case -> list the provider as a processor with its retention and training terms, and check which features you use store data longer than the default (privacy.processors-and-requests); [inferred] re-read the terms before launch, since each page carries a date or version history.
- skip when: [inferred] Only public, non-personal content ever goes to the model.
- story: Google's free-tier terms say human reviewers may read, annotate and process API input and output, after disconnecting it from the Google account, API key and Cloud project, and tell developers in bold not to submit sensitive, confidential or personal information (pd-gemini).
- source: Google, Gemini API Additional Terms of Service [doc pd-gemini]
- evidence: "Do not submit sensitive, confidential, or personal information to the Unpaid Services."

### llm.output-untrusted
- phase: security
- ask: Before model output reaches a browser, a database query, a shell, a file path or another service, is it validated and encoded like any other untrusted input?
- drives: Output encoding per destination; parameterized queries; content security policy; structured output checked by ordinary code.
- branches:
  - premise -> because output can be steered by the prompt, passing it on unchecked is like giving users indirect access to whatever receives it: cross-site scripting in browsers, server-side request forgery, privilege escalation or remote code execution behind (LLM05, "Description").
  - encode for where it lands -> HTML-encode for web pages, use parameterized queries for databases, apply a strict content security policy (LLM05 mitigations).
  - if output must follow a format -> specify the format and check it with deterministic code before using it (LLM01 mitigation 2).
  - log and monitor outputs for unusual patterns (LLM05 mitigations).
- skip when: [inferred] Output is displayed as plain text only, never rendered or passed on.
- source: OWASP Top 10 for LLM Applications 2025, LLM05 "Improper Output Handling", section "Description" (also "Prevention and Mitigation Strategies"; LLM01) [doc llm-owasp-05]
- evidence: "this behavior is similar to providing users indirect access to additional functionality."

### llm.system-prompt-not-control
- phase: security
- ask: Is anything in the system prompt secret (credentials, internal names, roles and permissions), and does any safety or access rule depend on the model obeying it?
- drives: What goes in prompts; where rules are enforced; external guardrails.
- branches:
  - assume the prompt leaks -> keep keys, connection strings, database names, user roles and permission structures out of it, in systems the model cannot read (LLM07 mitigation 1).
  - if a rule must always hold (no harmful content, no access beyond the user's rights) -> enforce it outside the model; prompt instructions can be overridden by injection (LLM07 mitigations 2–3; see llm.tool-permissions).
- skip when: [inferred] Never; it costs nothing to apply.
- source: OWASP Top 10 for LLM Applications 2025, LLM07 "System Prompt Leakage", section "Description" (also "Prevention and Mitigation Strategies") [doc llm-owasp-07]
- evidence: "the system prompt should not be considered a secret, nor should it be used as a security control."

### llm.retrieval-permissions
- phase: security
- ask: When the model retrieves documents to answer a question, can it only retrieve what the asking user is allowed to see, and can anyone plant content in what it retrieves?
- drives: Permission-aware retrieval; partitioning of the vector store by tenant or user group; source validation; retrieval logs.
- branches:
  - if all documents sit in one shared index -> partition it strictly and make retrieval permission-aware, so one class of users or one group cannot pull another's content into an answer (LLM08 mitigation 1; see saas.isolation-not-auth).
  - if content comes from many sources -> accept data only from trusted, verified sources, audit the knowledge base for hidden instructions and poisoning, and tag and classify data to control access (LLM08 mitigations 2–3).
  - limit what data the model can reach at all, on least privilege, and keep sensitive data out of what it may repeat (LLM02, "Access Controls", "Sanitization").
  - if documents carry permissions -> store access-control metadata (classification, owner, permitted roles and tenants) on every chunk, not only on the document, and check it at retrieval time, since permissions may have changed since ingestion; OWASP calls missing chunk-level controls the most common compliance failure in enterprise RAG deployments (rag-owasp, "Access Control Inheritance").
  - if a source document is deleted, loses permissions or expires -> remove its chunks, embeddings and cached answers as well; deletion has to be propagated explicitly (rag-owasp, "Data Deletion and Retention").
  - if answers are cached -> scope the cache by user, tenant and permission level, and invalidate entries when sources or permissions change (rag-owasp, "Caching Risks").
  - if embeddings are stored -> protect them like the source documents; they are not anonymised, and text has been reconstructed from them (rag-owasp, "Embedding Privacy").
  - if any step fails -> fail closed: when an access-control check fails, return nothing rather than a filtered subset; when retrieval fails, say the knowledge base is unavailable rather than answer from the model's memory (rag-owasp, "Fail-Closed Design").
  - keep immutable logs of what was retrieved for whom (LLM08 mitigation 4).
- skip when: [inferred] Retrieval only over public documents.
- source: OWASP Top 10 for LLM Applications 2025, LLM08 "Vector and Embedding Weaknesses", section "Prevention and Mitigation Strategies" (also LLM02 "Sensitive Information Disclosure") [doc llm-owasp-08]
- evidence: "Implement fine-grained access controls and permission-aware vector and embedding stores."

### llm.unbounded-consumption
- phase: operate
- ask: What stops one user, a script, or a runaway agent loop from running up model costs or exhausting capacity, and what does the feature do under that load?
- drives: Input size limits; per-user quotas and rate limits; timeouts; cost monitoring; degraded behaviour; what model internals the API exposes.
- branches:
  - limit each request -> cap input size, and set timeouts and throttling on expensive operations (LLM10 mitigations 1, 5).
  - limit each user -> rate limits and quotas per user, and dynamic resource management so no single user or request consumes too much (LLM10 mitigations 3–4; see bl.quota-experience, sre.request-classes).
  - watch it -> log and monitor usage for anomalies, and degrade gracefully under heavy load, keeping partial function (LLM10 mitigations 7, 9).
  - if the model is your own -> restrict exposure of logits and probabilities, which helps attackers copy the model's behaviour (LLM10 mitigation 2).
  - compare bsrs.cheapest-overload: a cheap request that costs you a model call is the new cheapest overload.
- skip when: [inferred] Internal use only, with spending capped at the provider.
- source: OWASP Top 10 for LLM Applications 2025, LLM10 "Unbounded Consumption", section "Description" (also "Prevention and Mitigation Strategies") [doc llm-owasp-10]
- evidence: "Unbounded Consumption occurs when a Large Language Model (LLM) application allows users to conduct excessive and uncontrolled inferences"

### llm.agent-tool-design
- phase: working
- ask: Are the tools an agent calls designed and tested as carefully as a human-facing interface, with formats the model writes easily and arguments that make mistakes hard?
- drives: Tool names, descriptions and parameters; input formats; testing of tool use; argument design.
- branches:
  - treat tool definitions as prompts -> describe each tool as you would to a junior developer, especially when tools are similar, and test many example inputs to see what mistakes the model makes ("Appendix 2: Prompt engineering your tools").
  - pick formats the model writes easily -> close to text it has seen, without overhead such as counting changed lines for a diff or escaping code inside JSON ("Appendix 2").
  - make mistakes hard ("poka-yoke") -> change arguments so the wrong call is harder to make ("Appendix 2").
  - plan as much effort for the agent-computer interface as for the human-computer interface ("Appendix 2", "Summary").
- skip when: [inferred] No tools; a single model call with fixed inputs.
- story: Building an agent for the SWE-bench coding benchmark, Anthropic spent more time on the tools than on the prompt. The model made mistakes with relative file paths after leaving the root directory; requiring absolute paths fixed it ("Appendix 2").
- source: Anthropic, "Building effective agents" (December 2024), section "Appendix 2: Prompt engineering your tools" (also "Summary") [doc llm-anthropic-agents]
- evidence: "Tool definitions and specifications should be given just as much prompt engineering attention as your overall prompts."
