# Generative AI platform cards (web source)

Source, fetched 2026-11-28, saved in the skill's sources/ folder:
- doc genai-platform: Chip Huyen, "Building A Generative AI Platform" (July 2024), https://huyenchip.com/2024/07/25/genai-platform.html. One practitioner's synthesis of common platform components; cited by section. Tool names in it are as of 2024.

### genai.model-gateway
- phase: boundaries
- ask: Will each application call model providers directly with its own API keys, or go through one gateway that holds the keys, decides which application may use which model, meters and limits spend, logs every call and handles provider failures?
- drives: Where provider keys live; per-application access to models; cost limits and chargeback; one place for logging, caching and guardrails; how provider API changes are absorbed.
- branches:
  - if every team calls providers directly -> organisational keys spread and leak, and each provider API change touches every application; give people access to the gateway instead, which becomes the single controlled point of access ("Gateway").
  - access and cost -> the gateway can say which user or application may use which model, and monitor and cap usage ("Gateway"; see llm.unbounded-consumption, bl.quota-experience).
  - since every call passes through it -> it is the natural place for load balancing, logging, analytics, and sometimes caching and guardrails; routing and scoring models usually live here too and are smaller than the generation models ("Gateway", "Router").
  - build or buy -> gateways are fairly simple, and many off-the-shelf ones exist ("Gateway").
- books differ: Huyen's gateway can route requests to alternative models when the primary API fails. Amazon's Builders' Library argues such fallback paths usually make outages worse unless both paths carry traffic all the time (see bl.avoid-fallback). A gateway that splits traffic across providers continuously satisfies both.
- skip when: [inferred] One application calling one model.
- source: Chip Huyen, "Building A Generative AI Platform" (July 2024), section "Step 3. Add Model Router and Gateway", "Gateway" [doc genai-platform]
- evidence: "you only give people access to the model gateway, creating a centralized and controlled point of access"

### genai.router
- phase: domain
- ask: Will every query go to one large model, or will a small classifier send each query to the cheapest adequate path: a help page, a human, a specialised model, or a stock reply for out-of-scope questions?
- drives: An intent classifier in front of generation; which intents reach which model; refusal of out-of-scope queries without a model call; clarifying questions.
- branches:
  - route by intent -> specialised paths can do better than one general model, and simple queries can go to cheaper models (for a support bot: password reset to the help page, billing mistakes to a human, technical issues to a model tuned for troubleshooting) ("Router").
  - if a query is out of scope -> decline with a stock reply, without spending a model call ("Router").
  - if the query is ambiguous -> a next-action predictor can ask for clarification ("Router").
  - routing models are typically smaller than generation models ("Gateway"; see applied.api-or-self-host on choosing the smallest model).
- skip when: [inferred] A single narrow task with one kind of query.
- source: Chip Huyen, "Building A Generative AI Platform" (July 2024), section "Router" [doc genai-platform]
- evidence: "Instead of routing all queries to an expensive model, you can route simpler queries to cheaper models."

### genai.pii-before-external-api
- phase: security
- ask: Before a prompt leaves for an outside model provider, is sensitive data detected and either blocked or masked, with a way to put it back into the answer?
- drives: Detection of sensitive data in prompts; block or mask; a reversible mapping for masked values; whether self-hosting removes the need.
- branches:
  - accept that it cannot be made airtight with third-party APIs; reduce it with detection guardrails for the classes you define, such as personal identifiers, faces, and phrases tied to your intellectual property ("Leaking private information to external APIs").
  - if sensitive data is found -> block the query, or mask the value with a placeholder and keep a reversible map so the response can be unmasked ("Leaking private information to external APIs").
  - if you self-host -> less need for input guardrails, but every guardrail is now yours to build ("Guardrail tradeoffs"; see applied.api-or-self-host).
- skip when: [inferred] All models run inside your own network and boundary.
- story: In 2023 Samsung employees pasted proprietary information into ChatGPT, and Samsung banned ChatGPT that May ("Leaking private information to external APIs").
- source: Chip Huyen, "Building A Generative AI Platform" (July 2024), section "Leaking private information to external APIs" (also "Guardrail tradeoffs") [doc genai-platform]
- evidence: "There’s no airtight way to eliminate potential leaks when using third-party APIs."

### genai.guardrails-vs-streaming
- phase: operate
- ask: Will responses stream to the user token by token, and if so, how will output checks stop an unsafe or wrong answer that has already been shown; and what happens to queries the model keeps failing?
- drives: Streaming vs whole-response delivery; where output checks run; retry policy for empty or malformed output; parallel calls; handoff to people.
- branches:
  - if streaming -> partial responses are hard to evaluate, so unsafe content may reach the user before the guardrail decides ("Guardrail tradeoffs").
  - guardrails vs latency -> a minority of teams skip guardrails for speed; most find the risk costs more than the added latency ("Guardrail tradeoffs").
  - if output is empty or malformed -> retrying helps because outputs vary, but each retry doubles calls and, done after failure, doubles latency; sending two calls at once and picking the better keeps latency down at higher cost ("Failure management").
  - if a query is too hard -> hand it to a human, triggered by key phrases or a model that decides when to escalate ("Failure management"). See applied.hallucination-guardrails, sre.retry-behavior.
- skip when: [inferred] Batch generation that no user watches in real time.
- source: Chip Huyen, "Building A Generative AI Platform" (July 2024), section "Guardrail tradeoffs" (also "Failure management") [doc genai-platform]
- evidence: "Output guardrails might not work well in the stream completion mode."

### genai.cache-layers
- phase: data
- ask: Which model results will be cached: exact repeats (a summary by item ID, a repeated retrieval query), or semantically similar queries, and what does a wrong cache hit cost?
- drives: Exact caches for generation and retrieval results; whether to run a semantic cache; similarity thresholds; cache keys.
- branches:
  - exact cache -> store results by item or query and reuse them; most attractive for multi-step or slow queries (retrieval, SQL, web search) ("Exact cache").
  - semantic cache (reuse the answer to a similar question) -> its value is doubtful: it depends on good embeddings, working vector search and a well-set similarity threshold, a false match returns a wrong answer, and the lookup itself costs a vector search ("Semantic cache").
  - [inferred] if results depend on who asks -> include the user's permissions or tenant in the cache key, or one user's answer can reach another (see llm.retrieval-permissions, saas.isolation-not-auth).
  - see bl.cache-modes for what happens when the cache is empty or down, and applied.api-or-self-host for serving answers that already passed the guardrails.
- skip when: [inferred] Every request is unique.
- source: Chip Huyen, "Building A Generative AI Platform" (July 2024), section "Semantic cache" (also "Exact cache") [doc genai-platform]
- evidence: "semantic cache’s value is more dubious because many of its components are prone to failure."
