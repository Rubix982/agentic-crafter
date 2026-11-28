# Applied LLMs cards (web source)

Source, fetched 2026-11-28, saved in the skill's sources/ folder:
- doc applied-llms: Yan, Bischof, Frye, Husain, Liu & Shankar, "Applied LLMs - What We've Learned From A Year of Building with LLMs" (2024), https://applied-llms.org/. Practitioner write-up from people who built LLM products; cited by section number. Model names and prices in it are as of 2024.

### applied.eval-from-day-one
- phase: first-slice
- ask: Before an LLM feature ships, which evaluations will run on every change to its prompt, retrieval or model: assertions built from real examples, a model grading pairs of outputs, people labelling outputs?
- drives: An eval suite in the build pipeline; how human feedback is collected; what counts as a regression; the data flywheel from labels to better prompts or models.
- branches:
  - start with assertions -> take real input/output samples and write checks with at least three criteria (phrases that must or must not appear, length ranges, code that must run); run them on any change to the pipeline (1.4.1). Fewer than three criteria suggests the task is not well defined (1.4.1).
  - if using a model as the judge -> compare pairs instead of scoring one output, run each pair twice with the order swapped, allow ties, ask for reasoning first, and keep response lengths similar; it usually gets the direction right, but the size of the difference is noisy (1.4.2).
  - if people label outputs -> ask yes/no or "which is better", not 1-to-5 ratings; Llama 2's authors reported pairwise comparisons at about $3.5 a unit against $25 for written responses (1.4.5).
  - beware optimizing for one eval; a benchmark that becomes a target can hurt real performance (1.4.4).
  - use people's feedback on the live product to find defects and feed labels back into prompts or fine-tuning (3.3.2). See llm.simplest-that-works.
- skip when: [inferred] No model output reaches users or downstream systems.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "3.3.2 Build evals and kickstart a data flywheel" (also 1.4.1–1.4.5) [doc applied-llms]
- evidence: "Even teams that are just getting started need evals."

### applied.hallucination-guardrails
- phase: operate
- ask: When the model produces output it should not (invented facts, values for fields that do not exist, answers with no supporting source), what catches it before a user sees it?
- drives: Checks after generation (factual consistency, PII, safety); behaviour when retrieval finds nothing; structured citations that code can verify; whether a failed check filters, regenerates or escalates.
- branches:
  - expect it -> the authors put factual inconsistency at a baseline of 5–10%, and providers told them it is hard to get below 2% even for summaries (1.4.8).
  - do not rely on the model to say "unknown" -> it will often return confident values anyway, and token probabilities are a poor guide to correctness (1.4.7).
  - check after generation -> a factual-consistency guardrail that filters or regenerates; evals that need no reference answer can run as guardrails on live traffic (1.4.6, 1.4.8).
  - if retrieval finds nothing relevant -> answer "I don't know" in code, without calling the model (1.4.7).
  - if output cites its sources in a structured form -> verify in code that each cited source was in the retrieved context (1.4.8).
  - small classifiers can do the checking cheaply; the authors cite a fine-tuned DistilBART detecting hallucinations at ROC-AUC 0.84 (2.2.4). See sre.late-vs-wrong-data for holding output that may be wrong.
- skip when: [inferred] Output is creative or exploratory, and users know it is unverified.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "1.4.8 Hallucinations are a stubborn problem" (also 1.4.6, 1.4.7, 2.2.4) [doc applied-llms]
- evidence: "factual inconsistencies are stubbornly persistent and more challenging to detect"

### applied.pin-models
- phase: operate
- ask: Is the model version pinned in production, and how is a new model or provider tested before it replaces the current one?
- drives: Pinned model versions; a shadow pipeline on newer models; evals before and after a switch; planning for provider deprecations.
- branches:
  - pin the version -> a provider's model can change underneath you; pinning avoids surprise changes in behaviour and customer complaints (2.2.3).
  - run newer models in a shadow pipeline that mirrors production, and switch only after their outputs are validated (2.2.3).
  - expect migration work -> prompts do not carry over cleanly; Voiceflow saw a 10% drop on intent classification moving between two versions of the same model (2.2.2).
  - providers also deprecate models, one of the reasons the authors give for self-hosting (3.1.3; see applied.api-or-self-host). Compare sre.canary-before-full-rollout and saas.one-version-for-all.
- skip when: [inferred] Self-hosted models whose weights only change when you change them.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "2.2.3 Version and pin your models" (also 2.2.2, 3.1.3) [doc applied-llms]
- evidence: "Pinning model versions in production can help avoid unexpected changes in model behavior"

### applied.retrieval-baseline
- phase: data
- ask: Will retrieval start from keyword search and add embeddings as a hybrid, or rely on embeddings alone, and will new knowledge come from retrieval or from fine-tuning?
- drives: The search stack behind retrieval; how relevance is judged; whether the model is fine-tuned; how documents are removed or partitioned.
- branches:
  - if embeddings alone -> they struggle with names, acronyms and IDs, and users who are used to keyword search expect exact matches; use keyword search (BM25) as the baseline and in a hybrid (1.2.2).
  - for new knowledge -> prefer retrieval to fine-tuning: indices are cheaper to keep current, a bad document can be dropped at once, and indices can be partitioned per organization (1.2.3; see llm.retrieval-permissions).
  - fine-tune only when prompting falls well short; it brings labelling, evaluation and self-hosting costs, and if prompting gets you 90% of the way it may not be worth it (1.3.5).
  - retrieval quality is limited by how relevant, dense and detailed the retrieved documents are (1.2.1).
- skip when: [inferred] The model needs no information beyond the user's input.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "1.2.2 Don't forget keyword search" (also 1.2.1, 1.2.3, 1.3.5) [doc applied-llms]
- evidence: "Vector embeddings do not magically solve search."

### applied.look-at-the-data
- phase: operate
- ask: Will someone on the team read a sample of real model inputs and outputs every day, and check that the test data still looks like production?
- drives: Logging of model inputs and outputs (and its privacy rules); a daily review habit; checks for skew between test and production inputs.
- branches:
  - log inputs and outputs and review a sample daily -> failure modes are unpredictable, and the team's own idea of "good" shifts as they see more data, so criteria written up front are incomplete (2.1.2).
  - check for development-production skew -> structural (formats, casing, typos) and semantic; measure it periodically, starting with simple signals such as input and output length (2.1.1).
  - logging real inputs means storing user data; see ddia.personal-data and saas.isolation-not-auth for who may read it.
- books differ: The AWS Generative AI Lens's platform scenario logs inference requests with metadata but not personal data, for security and audit (awsai.derived-data). Reading real outputs daily, as here, means storing their content; [inferred] keep such logs with the product team under access and retention rules.
- skip when: [inferred] Never for a feature in production; the sample can be small.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "2.1.2 Look at samples of LLM inputs and outputs every day" (also 2.1.1) [doc applied-llms]
- evidence: "Input-output pairs from production are the “real things, real places” (genchi genbutsu) of LLM applications, and they cannot be substituted."

### applied.hitl-and-risk
- phase: domain
- ask: Does the AI suggest and the user confirm, act silently in the background, or only check the user's work afterwards, and how much can go wrong if it is wrong?
- drives: The interaction pattern; how corrections are captured as labels; the bar for accuracy and safety; whether to start internal or customer-facing.
- branches:
  - suggest, then let the user confirm or edit -> lowers the user's effort, keeps them in control, and every correction becomes a label; the other two patterns put the burden on the user or give them no control (2.3.2).
  - if customer-facing in medicine or finance -> a very high bar for safety and accuracy; internal uses such as classification or summarization can move faster, and many companies start there (2.3.4).
- skip when: [inferred] Fully automated back-office tasks with no user in the loop and low stakes.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "2.3.4 Calibrate your risk tolerance based on the use case" (also 2.3.2) [doc applied-llms]
- evidence: "For a customer-facing chatbot offering medical or financial advice, we’ll need a very high bar for safety and accuracy."

### applied.buy-generic-llm-features
- phase: scale-and-stakes
- ask: Is this LLM feature part of what makes the product distinctive, or a general capability many vendors sell, such as text-to-SQL, a chatbot over your documentation, or a support bot over your knowledge base?
- drives: Build or buy for each LLM feature; where AI engineering effort goes.
- branches:
  - if it is a general capability -> buy it; the authors name text-to-SQL, a docs chatbot and a knowledge-base support bot as features a product company should not build, because the gap from demo to dependable component is large and many vendors are working on it (3.2.4).
  - if it serves the product's core goals -> build it (3.2.4). See ddd.core-domain and ddd.generic-parts-sourcing for the same rule outside AI.
- skip when: [inferred] The company's product is the LLM feature itself.
- story: The authors warn against "vanity AI features", bolted on at extra cost and lower quality (3.2.4).
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "3.2.4 Don't Build LLM Features You Can Buy" [doc applied-llms]
- evidence: "Most successful businesses are not LLM businesses."

### applied.api-or-self-host
- phase: scale-and-stakes
- ask: Will the model be called through a provider's API or self-hosted, and which model size is the smallest that does the job?
- drives: Data flow to providers; rate limits and deprecations; cost at scale; latency; whether fine-tuning is possible.
- branches:
  - start with provider APIs -> least effort while finding product fit (3.1.3).
  - self-host if confidential data may not leave your network (as in healthcare and finance), if rate limits, deprecations or usage rules get in the way, or when cost at scale justifies it (3.1.3).
  - once the task works -> try smaller models; with good prompts or a workflow they often match a large model at lower latency and cost (2.2.4).
  - cache where inputs repeat -> keyed by item ID for things like summaries, which also lets you serve responses that already passed the guardrails (1.3.4; see bl.cache-modes).
- skip when: [inferred] A prototype or internal tool where data rules allow any provider.
- source: Yan et al., "What We've Learned From A Year of Building with LLMs" (2024), section "3.1.3 Start with inference APIs, but don't be afraid of self-hosting" (also 1.3.4, 2.2.4) [doc applied-llms]
- evidence: "self-hosting may be the only way to use models without sending confidential / private data out of your network"
