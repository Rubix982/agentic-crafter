**Why empty_cache() doesn't help**

Most of the 10 GB gap between the two numbers is not leaked. PyTorch keeps memory it has freed in its own cache so it can reuse it, and nvidia-smi still counts that cache as used. The CUDA context adds a few hundred MB more. `memory_allocated()` (12 GB) is what live tensors hold. `memory_reserved()` is what PyTorch holds in total, and that is the number to compare with nvidia-smi.

`empty_cache()` gives unused cached blocks back to the driver so other programs can use them. It frees no live tensors, so it never gives PyTorch itself more room. Calling it after every batch just forces PyTorch to request that memory again on the next batch, so you lose speed and gain no headroom.

**Two likely causes. Check which one you have.**

1. **Fragmentation (most likely with batch sizes from 1 to 64).** The PyTorch docs use nearly your case as their example. When batched inference changes batch size between calls, each layer leaves small leftover gaps in the cached blocks. In a model 50 or more layers deep, those gaps add up until a large allocation fails even though plenty of memory is nominally free.
   - Signs: `memory_allocated()` levels off around 12 GB while reserved memory climbs.
   - The OOM message says a large amount is "reserved by PyTorch but unallocated."
   - In `torch.cuda.memory_stats()`, `num_alloc_retries` and `inactive_split_bytes` rise.
2. **Growth (live tensors kept across batches).** Some code keeps GPU tensors alive. Common culprits are outputs held in a queue, cache or log, or inference run without `torch.inference_mode()` so the autograd graph is kept.
   - Sign: `memory_allocated()` itself climbs slowly over hours. Allocator settings cannot fix this.

**What to do**

1. **Measure first.** Every N batches, log `memory_allocated`, `memory_reserved`, `max_memory_allocated`, `num_alloc_retries` and the batch size. A few hours of this tells you which cause you have.
2. **Remove `empty_cache()` from the hot path.**
3. **Set `PYTORCH_ALLOC_CONF=expandable_segments:True`** in the environment before CUDA initialises. On older PyTorch versions the name is `PYTORCH_CUDA_ALLOC_CONF`, which newer versions still accept as an alias. This is PyTorch's documented fix for fragmentation from changing sizes. `max_split_size_mb:<n>` is a fallback for workloads that only just fit.
4. **Limit the range of shapes.** Pad batches up to a few fixed sizes, such as 1, 8, 16, 32 and 64, so allocation sizes repeat and blocks get reused cleanly. If inputs also vary in length, bucket the length too, and cap each batch by total tokens or elements rather than by item count. Fixed shapes also make CUDA graphs or `torch.compile` practical later.
5. **Warm up at startup.** Run the largest batch you serve (64, at maximum length) once, so peak memory is reserved and the job fails at startup rather than at hour five if it cannot fit.
6. **If allocated memory is growing, find what holds it.**
   - Call `torch.cuda.memory._record_memory_history(max_entries=100_000)` at startup.
   - Call `torch.cuda.memory._dump_snapshot("snap.pickle")` when allocated memory passes a threshold, or in your OOM handler.
   - Drag the file into pytorch.org/memory_viz. It shows the stack trace that allocated each block that is still alive.
   - Usual fixes: wrap inference in `torch.inference_mode()`, call `.cpu()` or `.item()` on results before storing them, and bound any per-request caches.
   - Compare two snapshots taken an hour apart and see what grew.
7. **Make the service survive an OOM.** Catch `torch.cuda.OutOfMemoryError`, dump a snapshot, split the batch in half and retry. Don't let one bad batch kill the process.

With your figures (12 GB live on a 24 GB card), you should almost certainly fit after steps 3 to 5, unless the snapshots show allocated memory rising. In that case it's a reference leak in your own code, and only step 6 will fix it.

Sources: PyTorch docs "CUDA semantics" (caching allocator, empty_cache, expandable_segments, the varying-batch-size fragmentation example) and "Understanding CUDA Memory Usage" (memory snapshots); Brendan Gregg, "Memory Leak (and Growth) Flame Graphs" (telling growth from a leak).