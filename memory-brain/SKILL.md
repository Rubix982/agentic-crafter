---
name: memory-brain
description: Memory and speed in data jobs, services, GPU training and AI agents, with the fixes often missed. CPU and RAM: find the bottleneck first (USE; high %CPU can mean stalled on memory); one machine before a cluster; settings that multiply under load (work_mem, Spark, JVM); cache lines and access order; struct padding; false sharing; GCs in containers (GOMEMLIMIT, cgroups, OOM killer); stale caches; growth or leak. GPU: where training memory goes (16-18 bytes/parameter with Adam); recomputation; ZeRO, FSDP, offload; fp16, bf16; int8, 4-bit, grouped-query attention; FlashAttention; compute-, memory- or overhead-bound; PyTorch's allocator and CUDA OOM. Agents: context as a budget (lost in the middle, context rot); kinds of memory; paging (MemGPT, memory tool); ranking recalls; add, update, forget; compaction, notes, sub-agents; reflections and skill libraries; testing memory. Low level: vectorizer remarks, restrict, fast-math risks, hand SIMD, branchless code, accumulators, honest benchmarks. From papers, Gregg, Drepper, Slotin, Agner Fog, and Linux, LLVM, GCC, PyTorch, NVIDIA and Anthropic docs, quotes checked. Use when code is slow, runs out of memory, is killed, scales badly or keeps growing; when sizing GPU memory; or when designing what an agent remembers.
---

# Memory brain

Cards on memory and speed: CPU and RAM, GPU, what AI agents remember, and low-level code (SIMD, branches, compiler output), each with its question, what it drives, if → then branches, when to skip it, a story from the source, and quotes checked against the saved document. Thirty-two cards as of 2026-12-29 (nine on CPU and RAM, `mem.*`; eight on GPU memory, `gpumem.*`; eight on agent memory, `agentmem.*`; seven on low-level code, `lowlevel.*`) (`index | wc -l` for the current count).

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables.
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top cards for a memory or CPU question.
- `show ID...`: the whole card, then where each quote was checked.
- `page DOC`: the saved source, if it is on this machine; otherwise its URL and the recorded checks.

## Workflow

1. **Answer from the user's situation first**: their job, data size, language, machine or container, and what they observed. The cards check that answer; they do not replace it.
2. **Find the bottleneck before changing anything** (mem.which-resource; on a GPU, gpumem.compute-memory-or-overhead). If they have only a %CPU or GPU-Util figure, ask for a measure that separates computing from waiting before advising on code. For a model that does not fit, do the arithmetic of gpumem.where-training-memory-goes first.
3. **Read the index and `show` the cards the symptom points to**:
   - slow, or not faster with more machines → mem.one-machine-first, mem.access-pattern;
   - slower with more threads → mem.false-sharing;
   - out of memory, killed, or slow near a limit → mem.engine-memory-settings, mem.runtime-and-container-limits;
   - too many records in RAM → mem.struct-layout, mem.engine-memory-settings;
   - wrong or old values → mem.stale-cache-entries;
   - memory that keeps rising → mem.growth-or-leak;
   - a model does not fit for training or fine-tuning → gpumem.where-training-memory-goes first, then gpumem.activations-and-recompute, gpumem.shard-or-offload, gpumem.precision, gpumem.shrink-the-weights;
   - CUDA out of memory, or nvidia-smi figures that do not add up → gpumem.allocator-and-oom;
   - a GPU job slower than expected, or long contexts → gpumem.compute-memory-or-overhead, gpumem.attention-io;
   - serving: KV cache per conversation, paged reservation and batching are in the system-design brain (gpu.memory-per-conversation, gpu.memory-reservation, gpu.continuous-batching);
   - an agent forgets, loses the thread in long sessions or answers from the wrong part of a long context → agentmem.context-is-a-budget, agentmem.compact-notes-or-subagents;
   - designing what an agent keeps between sessions → agentmem.kinds-of-memory, agentmem.page-in-and-out, agentmem.what-to-retrieve, agentmem.write-update-forget;
   - an agent that should learn from its attempts → agentmem.learn-from-attempts; proving memory works → agentmem.test-the-memory;
   - a measured hot loop that is still slow → lowlevel.read-what-the-compiler-did first, then lowlevel.help-the-vectorizer, lowlevel.branch-or-branchless, lowlevel.dependency-chains, lowlevel.simd-by-hand, lowlevel.give-the-compiler-facts;
   - a benchmark result that might be noise → lowlevel.benchmark-honestly.
4. **Give numbers with their source and their age**: Drepper's latencies are for a 2007 Pentium M, and Gregg's IPC split of 1.0 is a rule of thumb he says he made up. Say so, and tell the user how to measure their own.
5. **Prefer a check the user can run** (a `perf stat` line, a `sizeof` or `static_assert`, a setting to read back) over a claim.
6. Put the sources of the points the cards changed in one closing line; do not name the brain or the cards in the answer.

## Limits

- Thirty-two cards from web sources and papers; the user's library has no book on memory or CPU performance. Drepper's paper is from 2007 and its cycle counts are for one old processor; the ratios hold, the numbers do not.
- Recall before reading, low-level batch (R-197): of 16 claims, 14 were supported and 2 partly (AVX-512 lowering clock speed and a 10-20% figure for profile-guided optimisation are not in these sources); none was wrong. Cycle counts are from the sources' own processors (Slotin's Zen 2; Fog's figures span processor generations).
- Recall before reading, agent batch (R-196): of 16 claims, 13 were supported, 2 partly and 1 not checkable here; one part was wrong: Mem0 does not beat full context on accuracy (full context keeps a slight edge; Mem0 wins on cost and latency). Agent-memory sources are 2023-2025 papers, engineering posts and product docs; the product docs (memory tool, context editing, Claude Code) change often.
- Recall before reading, GPU batch (R-195): of 16 claims, 13 were supported and 3 partly (Llama 2's key/value head count and an A100 ops:byte figure are not in these sources; bf16's freedom from loss scaling is not stated in them); none was wrong. The sources' additions: Hugging Face counts 18 bytes per parameter where ZeRO counts 16; fp16 fine-tuning of bf16-pretrained models overflows; int8 is slower than fp16 below 6.7B parameters; PyTorch's allocator setting is now PYTORCH_ALLOC_CONF.
- Recall before reading, CPU batch (R-194): of 17 claims written from memory, 12 were supported, 4 partly (Drepper's table has no L3 figure; structure of arrays loses when every field is read; the garbage-collected-language and NumPy parts of two claims are not in these sources) and 1 could not be checked (per-process caches); none was wrong. The cards add the sources' specifics and corrections more than new ideas.
- Tested once on answers (E-082): on eight memory problems written by the card author, Opus 5.5 with this brain stated all 32 of the specifics fixed in advance, against 28 without it (better on 4, tied on 4, worse on none); neither made any of seven planted errors; the brain cost about 2.3 times as much per answer and wrote about 13% more. Plain Opus already knows most of this; the brain's gain is the last few specifics and saying where each number comes from.
- Covers CPU caches and RAM, engines and runtimes, and GPU memory in training and fine-tuning; serving-side GPU memory stays in the system-design brain. Agent memory is covered for design, not for any one framework. Low-level cards cover C and C++ on x86 with GCC and Clang; other languages and Arm appear only where a source mentions them.
- GPU figures come from the papers' own hardware (V100, A100) and benchmarks; "no degradation" from quantisation is on their tasks, not yours.
