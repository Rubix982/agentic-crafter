# E-023 · ChatGPT at scale: what the 10 gpu.* cards change

Baseline: chatgpt-baseline.md (answer given 2026-11-28, before any gpu.* card existed).
I wrote the baseline and the cards and judged them myself; not blind.

## Per card

| Card | Mark | Baseline part | What it adds or changes |
|---|---|---|---|
| gpu.capacity-over-the-day | **change** | Part 2: "when demand jumps, the only choices are to limit it or refuse it" | Wrong as stated. Capacity can move between serving and deferrable work (research, training, batch): DeepSeek serves on all nodes by day and gives nodes to research and training at night, with off-peak discounts. A third choice is taking capacity back from deferrable work at peaks. |
| gpu.count-tokens-not-requests | sharpen | Part 2: per-plan message caps | A message cap does not cap GPU use; DeepSeek balances by input tokens and per-conversation memory, and prices cached input, other input and output separately. Caps should count tokens and context, not only messages. |
| gpu.cap-reply-length | sharpen | Part 2: limits | Cap reply length; output is the dear side (about 4x uncached input at DeepSeek). |
| gpu.overload-admission | sharpen | Part 2: "refusing quickly beats answering slowly" | Measure "full" as predicted latency against two targets; reject before the prompt stage (4,183 -> 3,771 rejections); predict ahead or the stages oscillate (-> 3,589). |
| gpu.two-latency-targets | sharpen | Part 3: streaming | Two targets, first token and time between tokens; bigger batches slow the second, slow state fetches slow the first. |
| gpu.conversation-state-reuse | new point | not covered: "reusing work for shared text" | Keep each chat's working state between turns and route turns to where it sits; matched by prompt opening. |
| gpu.prompt-caching | new point | not covered: same | Shared instructions first, changing content last, append rather than rewrite; trimming history resets reuse. |
| gpu.memory-per-conversation | new point | — | Long chats fill GPU memory and cut users per GPU; context limits per plan. |
| gpu.defer-to-batch | new point | — | [inferred for this product] background calls nobody waits for (titles, memory updates, scheduled tasks) go to deferred capacity, not the live pool. |
| gpu.provider-limits | skip | — | Its own skip-when: the product runs its own models. Its ramp-limit branch (grow at most 50% per 15 minutes) is the provider protecting its GPUs, the other side of part 2's launch spikes. |

Tally: 1 change, 4 sharpen, 4 new points, 1 skip, 0 confirm (10).

## Not covered in the baseline: "how one GPU serves many users at once (batching requests together, reusing work for shared text such as a system prompt)"

**Partly closed.** Reuse of shared text: closed (gpu.conversation-state-reuse, gpu.prompt-caching). Batching: only its effects are carded (bigger batches slow time between tokens; memory per conversation caps batch size); how batching itself works is still not covered.

## Limits

- Not blind: same author for baseline, cards and marks.
- The change mark rests on reading "the only choices" literally; the baseline was right that interactive chat cannot be deferred.
- The ChatGPT design remains inferred from public material; nothing here is a claim about OpenAI's internals.
