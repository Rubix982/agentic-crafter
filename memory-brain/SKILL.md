---
name: memory-brain
description: Memory and CPU use in data jobs, services and GPU model training, with the fixes often missed. CPU side: find the bottleneck first (USE method; high %CPU can mean stalled on memory); one machine before a cluster (COST, spilling to disk); settings that multiply under load (PostgreSQL work_mem, Spark memory, JVM object overhead); cache lines, access order, structure of arrays, power-of-two strides; struct padding in C, Go, Rust, the JVM and Python's __slots__; false sharing; garbage collectors in containers (GOMEMLIMIT, cgroup memory.high and memory.max, OOM killer); stale cache entries (delete on write, leases); growth versus leaks. GPU side: where training memory goes (16-18 bytes per parameter with Adam, activations, fragmentation); checkpointing and selective recomputation; ZeRO stages, FSDP and CPU offload; fp16, bf16 and loss scaling; int8 and 4-bit quantisation (LLM.int8(), QLoRA) and grouped-query attention; FlashAttention's memory traffic; compute-, memory- or overhead-bound; PyTorch's caching allocator and CUDA out-of-memory errors. From papers (Drepper, ZeRO, FlashAttention, QLoRA and others), Gregg, and Linux, Go, PostgreSQL, Spark, DuckDB, PyTorch and NVIDIA docs, every quote checked. Use when a job is slow, runs out of memory (CPU or GPU), is killed in its container, scales badly, serves stale data or keeps growing, or when sizing memory to train or serve a model.
---

# Memory brain

Cards on memory and CPU use, on the CPU and on the GPU, each with its question, what it drives, if → then branches, when to skip it, a story from the source, and quotes checked against the saved document. Seventeen cards as of 2026-12-29 (nine on CPU and RAM, `mem.*`; eight on GPU memory, `gpumem.*`) (`index | wc -l` for the current count).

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
   - serving: KV cache per conversation, paged reservation and batching are in the system-design brain (gpu.memory-per-conversation, gpu.memory-reservation, gpu.continuous-batching).
4. **Give numbers with their source and their age**: Drepper's latencies are for a 2007 Pentium M, and Gregg's IPC split of 1.0 is a rule of thumb he says he made up. Say so, and tell the user how to measure their own.
5. **Prefer a check the user can run** (a `perf stat` line, a `sizeof` or `static_assert`, a setting to read back) over a claim.
6. Put the sources of the points the cards changed in one closing line; do not name the brain or the cards in the answer.

## Limits

- Seventeen cards from web sources and papers; the user's library has no book on memory or CPU performance. Drepper's paper is from 2007 and its cycle counts are for one old processor; the ratios hold, the numbers do not.
- Recall before reading, GPU batch (R-195): of 16 claims, 13 were supported and 3 partly (Llama 2's key/value head count and an A100 ops:byte figure are not in these sources; bf16's freedom from loss scaling is not stated in them); none was wrong. The sources' additions: Hugging Face counts 18 bytes per parameter where ZeRO counts 16; fp16 fine-tuning of bf16-pretrained models overflows; int8 is slower than fp16 below 6.7B parameters; PyTorch's allocator setting is now PYTORCH_ALLOC_CONF.
- Recall before reading, CPU batch (R-194): of 17 claims written from memory, 12 were supported, 4 partly (Drepper's table has no L3 figure; structure of arrays loses when every field is read; the garbage-collected-language and NumPy parts of two claims are not in these sources) and 1 could not be checked (per-process caches); none was wrong. The cards add the sources' specifics and corrections more than new ideas.
- Not yet tested on answers: no comparison exists of answers written with and without these cards.
- Covers CPU caches and RAM, engines and runtimes, and GPU memory in training and fine-tuning; serving-side GPU memory stays in the system-design brain. Agent memory (T-047) and SIMD, branchless code and reading the compiler's output (T-048) are planned as later batches.
- GPU figures come from the papers' own hardware (V100, A100) and benchmarks; "no degradation" from quantisation is on their tasks, not yours.
