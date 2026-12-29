# Why the numbers disagree and why it still crashes

**The gap is expected.** `memory_allocated()` counts only live tensors. nvidia-smi shows everything the process holds:

- PyTorch's **caching allocator pool** (`memory_reserved()`): freed tensor memory is kept for reuse, not returned to the driver.
- **CUDA context, cuBLAS and cuDNN workspaces**, and kernels: often 0.5–2 GB that PyTorch doesn't track.

So 12 GB allocated with 22 GB in use means roughly 8–9 GB is cached but unused, plus context overhead.

**Variable batch sizes cause fragmentation.** With batches from 1 to 64, tensor sizes change constantly. The allocator splits cached segments to serve small requests. Later, a large request (batch 64) needs a contiguous block. Free memory exists, but it's scattered across segments that each still hold a few live tensors. The allocator then can't satisfy the request and can't get more from the driver, so you hit OOM. The error message often shows a large "reserved but unallocated" figure, which confirms this. It takes hours because fragmentation accumulates slowly.

**`empty_cache()` doesn't help much.** It only releases segments that are *completely* free. A segment with even one live block stays put, so fragmentation survives. Calling it every batch also adds sync and re-allocation latency.

# What to do

**1. Confirm the diagnosis first.** Log `memory_allocated()`, `memory_reserved()`, and `memory_stats()["inactive_split_bytes.all.current"]` per batch.
- If `allocated` is flat but reserved and inactive-split bytes grow, the problem is fragmentation.
- If `allocated` itself creeps upward, you have a **real leak**. Common causes:
  - Not running under `torch.inference_mode()`, so autograd graphs are retained.
  - Storing GPU output tensors in lists, caches, or metrics instead of calling `.cpu()` or `.item()`.
  - Per-shape caches such as `cudnn.benchmark=True`, `torch.compile` recompiles, or CUDA graphs captured per shape.

  For leaks, use `torch.cuda.memory._record_memory_history()` and `_dump_snapshot()`, then view the snapshot at pytorch.org/memory_viz.

**2. Enable expandable segments.** This is usually the single biggest fix for variable shapes:
```bash
PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```
On PyTorch 2.1 and later, segments can grow in place instead of fragmenting into fixed-size chunks. Newer releases also accept the name `PYTORCH_ALLOC_CONF`. On older versions, try `max_split_size_mb:256` and/or `garbage_collection_threshold:0.8`.

**3. Bucket your shapes.** Pad batches to a few fixed sizes, e.g. {1, 4, 8, 16, 32, 64}, and do the same for sequence lengths if they vary. Fewer distinct shapes means better block reuse. It also makes `cudnn.benchmark`, `torch.compile`, and CUDA graphs viable, which usually improves throughput enough to pay for the padding.

**4. Warm up at startup.** Run the largest bucket first, then the smaller ones. The pool gets sized for the worst case before it fragments, and you find out at deploy time, not hours later, whether the max batch fits.

**5. Remove the per-batch `empty_cache()`.** Use it only in an OOM fallback path:
```python
try:
    out = model(batch)
except torch.cuda.OutOfMemoryError:
    torch.cuda.empty_cache()
    out = torch.cat([model(b) for b in batch.chunk(2)])
```
This turns a crash into a slower request.

**6. Leave headroom.** Check that nvidia-smi shows no other processes on the GPU. If 64 at peak is tight on 24 GB, cap the max batch (or max tokens per batch) instead of hoping.

In practice, **expandable segments plus shape bucketing plus `inference_mode`** resolves this pattern in most services. Verify with the per-batch stats that `reserved` plateaus after warmup.