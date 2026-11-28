# LLM feature cards (web sources)

Sources, fetched 2026-11-28, saved in the skill's sources/ folder; cited by entry and section, no page numbers:
- doc llm-owasp-01 … llm-owasp-10: OWASP Top 10 for LLM Applications 2025, entries LLM01, 02, 05, 06, 07, 08, 10, from https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/tree/main/2_0_vulns
- doc llm-anthropic-agents: Anthropic, "Building effective agents" (Erik S. and Barry Zhang, published 2024-12-19, page since updated), https://www.anthropic.com/engineering/building-effective-agents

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
  - also -> mark external content as untrusted, rate-limit actions, log what tools do, and test by treating the model as an untrusted user (LLM01 mitigations 6–7; LLM06 "Log and monitor", "rate-limiting"). Compare bsrs.smallest-trusted-core, bsrs.damage-by-access.
- books differ: The AWS Generative AI Lens, to save cost, runs input guardrails only on user input and new or unverified content, leaving "verified" search results and earlier turns unchecked (awsai.guardrail-scope). This card assumes any retrieved text can steer the model; what counts as verified is the decision.
- skip when: [inferred] The model has no tools and its output is only shown to the user who asked.
- source: OWASP Top 10 for LLM Applications 2025, LLM06 "Excessive Agency", section "Prevention and Mitigation Strategies" (also LLM01 "Prompt Injection") [doc llm-owasp-06]
- evidence: "Implement authorization in downstream systems rather than relying on an LLM to decide if an action is allowed or not."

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
