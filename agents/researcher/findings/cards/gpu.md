# GPU serving cards: what serving language models on scarce GPUs means for the application (web sources)

Sources, fetched 2026-11-28, saved in the skill's sources/ folder. The serving write-ups are written by the companies about their own systems; the provider documentation describes the providers' own services:
- doc gpu-mooncake: Qin et al. (Moonshot AI and Tsinghua University), "Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving" (arXiv 2407.00079v5, 2026; FAST 2025), https://arxiv.org/pdf/2407.00079. The serving platform behind the Kimi chat service. Cited by PDF page.
- doc gpu-deepseek: DeepSeek, "Day 6: One More Thing, DeepSeek-V3/R1 Inference System Overview" (GitHub, March 2025), https://github.com/deepseek-ai/open-infra-index (202502OpenSourceWeek). Cited by section; heading levels flattened in the saved copy.
- doc prov-openai-rate-limits, prov-openai-prompt-caching, prov-openai-batch: OpenAI API documentation pages "Rate limits", "Prompt caching" and "Batch API", https://developers.openai.com/api/docs/guides/ (fetched 2026-11-28; provider docs change often). Cited by section.
- doc prov-anthropic-rate-limits, prov-anthropic-prompt-caching, prov-anthropic-batch: Anthropic (Claude) API documentation pages "Rate limits", "Prompt caching" and "Batch processing", https://platform.claude.com/docs/ (fetched 2026-11-28). Cited by section.
- doc aws-genai-lens (see awsai.md) for reply length and reserved capacity.
- doc gpu-orca: Yu et al., "Orca: A Distributed Serving System for Transformer-Based Generative Models" (OSDI 2022), https://www.usenix.org/system/files/osdi22-yu.pdf. Cited by PDF page (p. 1 is the proceedings cover).
- doc gpu-vllm: Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention" (SOSP 2023), https://arxiv.org/pdf/2309.06180 (v1). Cited by PDF page.

Terms: the prompt phase ("prefill") reads the whole input at once; the reply phase ("decode") writes one token at a time. The "KV cache" is the working memory a model keeps for each conversation on the GPU; it grows with the conversation's length.

### gpu.two-latency-targets
- phase: scale-and-stakes
- ask: For each feature built on a model, what are the targets for time to first token and for time between tokens, and which matters more to its users?
- drives: Latency targets per feature; streaming; batch sizes in serving; prompt length; which work goes to interactive versus deferred serving.
- branches:
  - two numbers, not one -> a reply has a wait before the first token and then a speed; serving targets are set on both (p. 1).
  - throughput tricks cost latency -> bigger batches raise the time between tokens, and fetching saved conversation state from slower storage raises the time to first token, so maximizing throughput can break both targets (p. 2).
  - for scale: in a replay of real Kimi traffic the limits were 30 seconds to first token and 0.1 seconds per token; at those limits Mooncake handled about 75% more requests than a standard setup, where only 57% of requests met the per-token limit (p. 17). DeepSeek reports an average reply speed of 20–22 tokens per second (gpu-deepseek, "Statistics of DeepSeek's Online Service").
  - [inferred] long prompts delay the first token, so features that need a fast first word keep prompts short or reuse saved state (see gpu.conversation-state-reuse); streaming shows progress but does not shorten the wait (see genai.guardrails-vs-streaming).
  - compare ddia.response-time-target for setting targets on percentiles.
- skip when: [inferred] Batch generation nobody watches.
- source: Qin et al., "Mooncake" (arXiv 2407.00079v5), section "1.1 Motivation of Developing Mooncacke", p. 1 (also pp. 2, 17; gpu-deepseek) [doc gpu-mooncake]
- evidence: "These SLOs typically involve meeting latency-related requirements, mainly the time to first token (TTFT) and the time between tokens (TBT)."

### gpu.overload-admission
- phase: operate
- ask: When requests arrive faster than the GPUs can serve them, which requests are accepted, how is "full" measured, and are rejections made before any GPU work is spent on them?
- drives: Admission control; the load measure behind it; reject or defer-and-retry; where in the pipeline the decision is made; what users see when refused.
- branches:
  - expect overload -> GPU capacity grows far slower than demand, so serving every request is neither economical nor realistic; accept until a set load threshold, then reject or defer for retry (p. 12).
  - measure "full" as predicted latency against the targets (time to first token, time between tokens), not as requests in flight against capacity (p. 12; see gpu.two-latency-targets).
  - reject before the prompt phase, not after -> a request turned away after its prompt was processed wastes that work; in a replay of 23,000 real requests at twice speed, rejecting early cut rejections from 4,183 to 3,771 (p. 17).
  - if early rejection reacts to current load -> the prompt and reply stages swing in opposite phase because of the lag between them; predict the reply-stage load a short time ahead instead, which cut rejections to 3,589 (pp. 13–14, 17).
  - compare releaseit.behaviour-when-overloaded (refuse quickly rather than answer slowly) and bl.queue-backlog; see gpu.count-tokens-not-requests for why request counts mislead.
- skip when: [inferred] Capacity far above peak demand, for example a small internal tool on a provider's API.
- source: Qin et al., "Mooncake" (arXiv 2407.00079v5), section "7 Overload-oriented Scheduling", p. 12 (also pp. 13–14, 17) [doc gpu-mooncake]
- evidence: "processing every incoming request is neither economical nor realistic"

### gpu.count-tokens-not-requests
- phase: scale-and-stakes
- ask: Is capacity (load balancing, quotas, limits, prices) counted in tokens (input, cached input, output) and in per-conversation memory, or in requests?
- drives: The unit of capacity planning; how load is spread across GPUs; per-user and per-customer limits; pricing tiers; cost forecasts.
- branches:
  - load is not requests -> DeepSeek's prompt-stage balancer evens out input tokens per GPU, and its reply-stage balancer evens out per-conversation memory and request counts, because requests differ in length ("Achieving Optimal Load Balancing").
  - price by token kind -> DeepSeek's R1 price per million tokens: $0.14 for input already in cache, $0.55 for other input, $2.19 for output ("Statistics of DeepSeek's Online Service").
  - for scale: in one day DeepSeek served 608 billion input tokens, 56.3% of them from cache, and 168 billion output tokens ("Statistics of DeepSeek's Online Service").
  - [inferred] if per-user limits count requests (as in sdi.rate-limit-algorithm) -> a request with a long prompt or a long reply can cost far more than a short one, so a request cap does not cap GPU use; count input and output tokens, and cap reply length.
  - see gpu.overload-admission for measuring load as predicted latency, and azai.chargeback-and-quota for attributing usage.
- skip when: [inferred] Calls are few and uniform in size.
- source: DeepSeek, "Day 6: One More Thing, DeepSeek-V3/R1 Inference System Overview" (March 2025), section "Achieving Optimal Load Balancing" (also "Statistics of DeepSeek's Online Service") [doc gpu-deepseek]
- evidence: "Equalize input token counts per GPU (dispatch send load balancing), preventing prolonged processing on specific GPUs."

### gpu.conversation-state-reuse
- phase: data
- ask: Is the model's working state for a conversation or a shared prompt opening kept and reused, so the next request does not recompute it, and are requests sent to where that state already sits?
- drives: Where saved state lives (GPU, CPU memory, SSD); routing that weighs where state sits against how busy a server is; how the prompt is ordered so its opening stays the same; cache hit rate as a cost measure.
- branches:
  - reuse first -> in the prompt stage the main goal is to reuse saved state rather than recompute it; Mooncake keeps that state on the CPU memory and SSDs of the GPU servers, which are otherwise underused (pp. 1–2).
  - route to the state -> placing requests by where their saved state sits and by queue length gave a lower time to first token than random or plain load-balanced placement (p. 12); but the server with the longest match may be busy, so sometimes another server is the better choice (p. 10).
  - state on slower tiers can break the first-token target; copy the most used blocks to several servers and move the least used out (p. 2).
  - matching is by prompt opening -> saved state is stored in blocks, each keyed by a hash of that block together with all blocks before it (p. 5; the released traces use 512-token blocks, p. 7). So a change near the start of a prompt (edited early history, a timestamp or per-turn retrieval results placed at the top) changes every later key and nothing after it is reused; one provider's caching guide states the same rule (see gpu.prompt-caching).
  - for scale: 56.3% of DeepSeek's daily input tokens hit its on-disk cache, and cached input is priced at about a quarter of other input (gpu-deepseek, "Statistics of DeepSeek's Online Service").
  - see azai.chat-state-and-recovery (keep an active chat on one back end) and genai.cache-layers.
- skip when: [inferred] Single-turn requests with no shared opening.
- source: Qin et al., "Mooncake" (arXiv 2407.00079v5), section "1 Introduction", p. 2 (also pp. 1, 5, 7, 10, 12; gpu-deepseek) [doc gpu-mooncake]
- evidence: "In the prefill stage, the main objective is to reuse the KVCache as much as possible to avoid redundant computation."

### gpu.memory-per-conversation
- phase: scale-and-stakes
- ask: How much GPU memory does each active conversation hold, given its context length, and how does that limit how many users one GPU serves?
- drives: Context length limits per plan; trimming or summarizing old history; model choice; how many conversations each GPU can serve.
- branches:
  - the reply stage packs as many conversations as possible into one batch, limited by the time-between-tokens target and by how much saved state fits in GPU memory (p. 2).
  - a request's memory cost is the size of its saved state times how long it is held (p. 9).
  - long contexts -> inputs can be 10 to 100 times longer than outputs (p. 8), and prompt-stage time grows faster than linearly with input length (p. 4).
  - for scale: DeepSeek reports an average of 4,989 tokens of saved context per output token, and its reply-stage balancer evens out this memory across GPUs (gpu-deepseek, "Statistics of DeepSeek's Online Service", "Achieving Optimal Load Balancing").
  - [inferred] if you call a provider's API -> long contexts show up as cost and latency, not memory; limits on context per plan and trimming or summarizing old turns are the levers you control, though trimming resets prompt-cache reuse (see gpu.prompt-caching). Compare applied.api-or-self-host.
- skip when: [inferred] Short single-turn calls.
- source: Qin et al., "Mooncake" (arXiv 2407.00079v5), section "5.2 Layer-wise Prefill", p. 9 (also pp. 2, 4, 8; gpu-deepseek) [doc gpu-mooncake]
- evidence: "Beyond computational power, the limited size of VRAM is also a precious resource"

### gpu.capacity-over-the-day
- phase: operate
- ask: GPU capacity is fixed in the short term while demand rises and falls through the day; what fills the quiet hours, and is deferrable demand moved there?
- drives: Scheduling of deferrable work (batch jobs, evaluations, training); off-peak pricing; how many GPUs serve at each hour; what the peak is sized for.
- branches:
  - DeepSeek serves on all nodes during the busy day and, at night, takes nodes away from serving for research and training ("Statistics of DeepSeek's Online Service").
  - for scale: over one day its serving peaked at 278 nodes and averaged 226.75 (8 GPUs each), about $87,072 a day at an assumed $2 per GPU-hour ("Statistics of DeepSeek's Online Service").
  - shift demand with price -> night-time discounts apply automatically off-peak ("Statistics of DeepSeek's Online Service").
  - [inferred] work nobody is waiting for (bulk summaries, evaluations, embedding backfills) belongs in the quiet hours or a deferred queue, not competing with live chat; see gpu.overload-admission (defer and retry) and sre.peak-load.
- skip when: [inferred] Flat demand, or capacity rented by the call from a provider.
- source: DeepSeek, "Day 6: One More Thing, DeepSeek-V3/R1 Inference System Overview" (March 2025), section "Statistics of DeepSeek's Online Service" [doc gpu-deepseek]
- evidence: "During low-load nighttime periods, we reduce inference nodes and allocate resources to research and training."

### gpu.provider-limits
- phase: operate
- ask: When the application calls a model provider, which limits will it hit first (requests, input tokens or output tokens per minute; a ramp limit on sudden growth), and what does it do on each kind of refusal?
- drives: Per-user limits inside the application; launch and ramp plans; retry and defer behaviour; reserved capacity purchases; how limits are watched.
- branches:
  - three meters -> limits count requests, input tokens and output tokens per minute (and some per day), and whichever fills first stops you; 20 tiny requests can exhaust a 20-requests-per-minute limit with almost no tokens used ("How do these rate limits work?"; also prov-anthropic-rate-limits "Rate limits").
  - provider limits are per organization or project, not per end user -> the application must set its own per-user limits, with a hard cap or manual review for users who exceed them, especially for bulk or programmatic features ("What are some steps I can take to mitigate this?").
  - ramp -> a sharp rise is refused even within the limits; one provider's rule of thumb above 1 million input tokens per minute is to grow by no more than 50% every 15 minutes ("Handle rapid traffic increases and model overload"). Plan launches around it; see releaseit.business-made-traffic-spikes.
  - two refusals -> "you are over your limit or rising too fast" (429) versus "the model is overloaded" (503); wait at least the Retry-After time plus a small random delay, and if the wait is longer than the request can afford, defer it instead of retrying sooner ("Handle rapid traffic increases and model overload", "What are some steps I can take to mitigate this?"). See sre.retry-behavior.
  - short windows -> a per-minute limit may be enforced per second, so bursts fail; limits are maximums, not guaranteed minimums (prov-anthropic-rate-limits "About rate limits").
  - providers differ: one counts only uncached input toward its input-token limit, so with an 80% cache hit rate a 2-million limit carries 10 million input tokens a minute (prov-anthropic-rate-limits "Rate limits"; see gpu.prompt-caching).
  - reserved capacity -> buy a short commitment first to check it helps, then a longer one for a lower unit price (aws-genai-lens p. 212; see azai.chargeback-and-quota).
- skip when: [inferred] The application runs its own models (see gpu.overload-admission instead).
- source: OpenAI API documentation, "Rate limits" (fetched 2026-11-28), section "How do these rate limits work?" (also "Handle rapid traffic increases and model overload", "What are some steps I can take to mitigate this?"; prov-anthropic-rate-limits; aws-genai-lens p. 212) [doc prov-openai-rate-limits]
- evidence: "Rate limits can be hit across any of the options depending on what occurs first."

### gpu.prompt-caching
- phase: data
- ask: Is each prompt ordered so the parts shared across requests come first and stay identical, is the shared part long enough and reused often enough to cache, and does trimming history work against it?
- drives: Prompt layout (instructions, tools, reference material, history, new input); where changing content goes; how history is trimmed or summarized; cache lifetime chosen; cost and limit forecasts.
- branches:
  - layout -> stable instructions and shared reference material first; timestamps, user-specific and other changing content at the end or in later messages; append new messages rather than rewriting earlier turns ("How to optimize prompt caching").
  - trimming costs reuse -> summarizing, compacting or truncating history changes the opening and resets cache reuse ("How to optimize prompt caching"). [inferred] Trim in large steps now and then rather than a little every turn, and weigh the saving in context against the lost reuse; compare gpu.memory-per-conversation.
  - price -> reused input is discounted by up to 95% ("Why prompt caching matters"), but writing to the cache costs more than plain input: 1.25 times for a lifetime of minutes, 2 to 2.5 times for a lifetime of hours ("Cache lifetime"; prov-anthropic-prompt-caching "Pricing"). Caching pays only if the opening is reused within its lifetime.
  - lifetimes and minimums differ by provider and model -> minutes to hours; openings shorter than 512 to 4,096 tokens, depending on the model, are not cached at all (prov-anthropic-prompt-caching "Caching strategies and considerations").
  - a session does not guarantee a hit; watch the hit rate ("Why prompt caching matters").
  - this is the application side of gpu.conversation-state-reuse; see gpu.provider-limits for caching raising throughput limits.
- skip when: [inferred] Short prompts with nothing shared between requests.
- source: OpenAI API documentation, "Prompt caching" (fetched 2026-11-28), section "How to optimize prompt caching" (also "Why prompt caching matters", "Cache lifetime"; prov-anthropic-prompt-caching) [doc prov-openai-prompt-caching]
- evidence: "Summarization, compaction, or context truncation can change the prefix and reset cache reuse."

### gpu.defer-to-batch
- phase: operate
- ask: Which model calls does nobody wait for (evaluations, bulk classification, embeddings, moderation backlogs, nightly summaries), and are they sent through deferred batch processing instead of competing with live requests?
- drives: Splitting interactive and deferred work at design time; per-item IDs and resubmission; result handling up to a day later; cost forecasts.
- branches:
  - price and room -> batch processing costs half the normal price and has substantially more rate-limit headroom ("Overview"; prov-anthropic-batch "Pricing").
  - fits -> evaluations, classifying large datasets, embedding content repositories ("Overview"); content moderation and bulk generation (prov-anthropic-batch "How the Message Batches API works").
  - time -> each batch completes within 24 hours, often sooner ("Overview"); one provider says most finish within an hour and batches expire after 24 hours (prov-anthropic-batch "How the Message Batches API works").
  - expiry -> unfinished requests are cancelled, completed ones are charged and returned; give every item its own ID so expired items can be found and resubmitted ("Batch expiration"; see ddia.retry-twice).
  - limits -> one provider caps a batch at 100,000 requests or 256 MB and keeps results for 29 days (prov-anthropic-batch "How the Message Batches API works").
  - compare gpu.capacity-over-the-day, the provider's side of the same split.
- skip when: [inferred] Every call has a user waiting.
- source: OpenAI API documentation, "Batch API" (fetched 2026-11-28), section "Overview" (also "Batch expiration"; prov-anthropic-batch) [doc prov-openai-batch]
- evidence: "Better cost efficiency: 50% cost discount compared to synchronous APIs"

### gpu.cap-reply-length
- phase: working
- ask: How long may each reply be, is there a hard cap, and where code reads the answer, does the model return a short fixed key instead of free text?
- drives: A maximum reply length per feature; prompt wording that asks for brevity; fixed-key output formats; output-token cost and time forecasts.
- branches:
  - keep replies as short as the use allows; set a hard cap on reply length, and ask for brevity in the prompt (p. 218).
  - if code consumes the answer -> ask for a key from a fixed set (True or False, 0 or 1) instead of prose; shorter, and more predictable (pp. 218–219).
  - output is the dear side -> DeepSeek prices output about four times uncached input (gpu-deepseek, "Statistics of DeepSeek's Online Service"); [inferred] and reply time grows with length at the time-between-tokens rate (see gpu.two-latency-targets); output also has its own per-minute limit (see gpu.provider-limits).
- skip when: [inferred] Long-form writing is the product.
- source: AWS, "Generative AI Lens - AWS Well-Architected Framework" (November 2025), best practice "GENCOST03-BP02 Control model response length", p. 218 (also p. 219; gpu-deepseek) [doc aws-genai-lens]
- evidence: "The costs of a foundation model are often measured in the lengths of the model's responses."

### gpu.continuous-batching
- phase: scale-and-stakes
- ask: If you serve your own models, does the serving engine let requests join and leave the running batch at every generated token, or does each batch run until its longest reply finishes?
- drives: Choice of serving engine; whether short and long jobs share a pool; how reply length affects everyone else's latency.
- branches:
  - batch per request -> requests that finish early cannot return to the client, and newly arrived requests wait until the whole batch is done (pp. 2, 5).
  - schedule per step -> run one generation step for the whole batch, return finished requests at once and admit new ones; Orca reports 36.9 times the throughput at the same latency against a request-batching system on a 175-billion-parameter model (pp. 2–3).
  - [inferred] under per-request batching one long reply holds up every short reply in its batch, so mixing short chat turns with long generations in one pool hurts; caps on reply length (gpu.cap-reply-length) limit the damage.
  - if you call a provider's API -> the provider makes this choice; see gpu.provider-limits instead.
- skip when: [inferred] The model is used only through a provider's API.
- source: Yu et al., "Orca: A Distributed Serving System for Transformer-Based Generative Models" (OSDI 2022), section "Abstract", p. 2 (also pp. 3, 5) [doc gpu-orca]
- evidence: "newly arrived requests have to wait until the current batch completely finishes"

### gpu.memory-reservation
- phase: scale-and-stakes
- ask: If you serve your own models, does the engine reserve GPU memory for each request's longest possible reply up front, or hand it out as the reply grows, and what happens to running requests when memory runs out?
- drives: Choice of serving engine; the maximum reply length setting; whether several answers are requested from one prompt; behaviour under memory pressure.
- branches:
  - reserving for the maximum (e.g. 2,048 tokens) wastes memory: in the systems the authors profiled, only 20.4% to 38.2% of the reserved memory held actual conversation state (p. 2).
  - hand memory out in small blocks as the reply grows -> near-zero waste and 2 to 4 times the throughput at the same latency, more with longer sequences and larger models (p. 1).
  - several answers from one prompt (parallel sampling, beam search) can share the prompt's memory; up to 55% saving for beam search (pp. 2, 4). [inferred] On such engines, asking for several candidates in one request is cheaper than separate requests.
  - out of memory -> the engine must preempt: vLLM serves first come, first served, preempts the latest arrivals first, evicts all of a sequence's memory or none, and later swaps it back from CPU memory or recomputes it (p. 8). [inferred] Under load, the newest replies can pause mid-stream.
  - [inferred] on engines that reserve for the maximum, the reply-length cap decides how many requests fit at once, so gpu.cap-reply-length is a throughput setting as well as a cost one.
  - scale: one token's state for a 13-billion-parameter model takes 800 KB (p. 4); see gpu.memory-per-conversation.
- skip when: [inferred] The model is used only through a provider's API.
- source: Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention" (SOSP 2023; arXiv 2309.06180v1), section "1 Introduction", p. 2 (also pp. 1, 4, 8) [doc gpu-vllm]
- evidence: "only 20.4% - 38.2% of the KV cache memory is used to store the actual token states"
