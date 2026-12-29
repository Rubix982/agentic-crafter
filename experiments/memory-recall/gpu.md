# R-195 · GPU memory in training and serving, from memory

Written 2026-12-29 by Claude from memory, before fetching or reading any source. Scored against the sources after the cards are written.

G1 Mixed-precision training with Adam needs about 16 bytes per parameter for model states: 2 for fp16 weights, 2 for fp16 gradients and 12 for the fp32 master weights, momentum and variance; ZeRO's example is a 1.5B-parameter GPT-2 that needs 24 GB for model states although its fp16 weights are 3 GB.
G2 ZeRO stage 1 partitions optimizer states across data-parallel GPUs (about 4x less memory), stage 2 also gradients (about 8x), stage 3 also parameters (reduction linear in the number of GPUs); stages 1 and 2 keep data parallelism's communication volume and stage 3 raises it by about 1.5x.
G3 PyTorch FSDP is the PyTorch-native form of ZeRO stage 3: it shards parameters, gradients and optimizer states, all-gathers each unit's parameters just before its forward and backward pass, and frees them afterwards.
G4 ZeRO-Offload moves optimizer states and the optimizer step to CPU memory and the CPU, so a model of about 13B parameters can be trained on one V100 GPU.
G5 Activations grow with batch size, sequence length and depth and often dominate training memory; gradient checkpointing (Chen et al. 2016) keeps only some activations and recomputes the rest in the backward pass, cutting memory to O(sqrt(n)) for n layers for about one extra forward pass (roughly 20-33% more compute).
G6 Korthikanti et al. (2022): recomputing only the attention parts that are large but cheap (selective recomputation), with sequence parallelism, cuts activation memory about 5x and the recomputation overhead from about 36% to a few percent; activation memory per transformer layer is about sbh(34 + 5as/h) bytes.
G7 Gradient accumulation fits a large effective batch by running several micro-batches and stepping the optimizer once, trading time for activation memory.
G8 Mixed precision training (Micikevicius et al. 2018): keep an fp32 master copy of the weights, compute in fp16, and scale the loss so small gradients do not underflow to zero in fp16; bf16 has fp32's exponent range and usually needs no loss scaling.
G9 FlashAttention (Dao et al. 2022): standard attention writes the N×N score matrix to HBM; FlashAttention tiles the computation in on-chip SRAM with an online softmax and recomputes in the backward pass, so memory is linear in sequence length, and it runs 2-4x faster despite more FLOPs because attention is memory-bound.
G10 A GPU's on-chip SRAM is about 20 MB in total on an A100 at about 19 TB/s, against 40-80 GB of HBM at about 1.5-2 TB/s; an operation is memory-bound when its arithmetic intensity (FLOPs per byte) is below the GPU's ops-to-bytes ratio (over 100 for A100 fp16); elementwise operations and normalisations are memory-bound, and fusing them helps.
G11 LLM decoding at small batch sizes is memory-bandwidth bound: every token reads all weights from HBM, so tokens per second is about bandwidth divided by model bytes; batching raises arithmetic intensity.
G12 LLM.int8() (Dettmers et al. 2022): plain int8 quantisation breaks down above about 6.7B parameters because of emergent outlier features; keeping the outlier dimensions (about 0.1% of values) in fp16 halves memory with no loss of quality.
G13 QLoRA (Dettmers et al. 2023): 4-bit NormalFloat (NF4) quantisation of the frozen base model, double quantisation of the quantisation constants and paged optimizers (unified memory to absorb spikes) let a 65B model be fine-tuned on one 48 GB GPU, matching 16-bit fine-tuning.
G14 Weight memory is parameters times bytes per parameter: a 7B model is 28 GB in fp32, 14 GB in fp16 or bf16, 7 GB in int8 and about 3.5 GB in 4-bit, plus KV cache and activations at inference.
G15 PyTorch's CUDA caching allocator keeps freed blocks reserved for reuse, so nvidia-smi shows reserved rather than allocated memory (torch.cuda.memory_allocated versus memory_reserved); empty_cache returns unused cached blocks but frees no tensors; fragmentation can cause an out-of-memory error while memory is free, which PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True helps; memory snapshots (_record_memory_history) show every allocation.
G16 Grouped-query attention (and multi-query attention) shares each key/value head among several query heads, shrinking the KV cache by that factor; Llama 2 70B uses 8 key/value heads.

## Scored 2026-12-29, after the cards were written

| Claim | Result | Against |
|---|---|---|
| G1 16 bytes per parameter; 24 GB for 1.5B GPT-2 | supported (Hugging Face's anatomy counts 18, with fp32 gradients) | zero, hf-anatomy |
| G2 ZeRO stages 4x, 8x, linear; 1.5x communication | supported | zero |
| G3 FSDP as PyTorch's ZeRO-3 | supported; missed hybrid sharding | fsdp-paper |
| G4 ZeRO-Offload, 13B on one V100 | supported; missed that gradients are offloaded too | zero-offload |
| G5 checkpointing, O(√n) for one extra forward | supported (ZeRO gives 33% overhead) | chen-sublinear, zero |
| G6 selective recomputation, 5x, 36% to a few % | supported (2% at 530B and 1T) | korthikanti |
| G7 gradient accumulation | supported | hf-anatomy |
| G8 master copy, loss scaling, bf16 | partly: master copy and loss scaling supported; bf16 needing no scaling is not stated; missed that bf16-pretrained models overflow in fp16 | mixed-precision, pt-amp |
| G9 FlashAttention | supported (up to 3x across 128-2K, 7.6x on GPT-2 attention) | flashattention |
| G10 SRAM, HBM, ops:byte | partly: A100 SRAM 20 MB at 19 TB/s and HBM 40 GB at 1.5 TB/s supported; the A100 ops:byte figure is not in these sources (V100: 40-139); elementwise memory-bound and fusion supported | flashattention, nvidia-gpu-perf, he-brrr |
| G11 decoding is bandwidth-bound | supported (mechanism; the tokens-per-second formula is not stated) | gqa, nvidia-gpu-perf |
| G12 LLM.int8() | supported; missed that it is slower than fp16 below 6.7B | llm-int8 |
| G13 QLoRA | supported | qlora |
| G14 bytes per parameter by format | supported (arithmetic) | hf-anatomy, qlora |
| G15 PyTorch allocator | supported; the setting is now PYTORCH_ALLOC_CONF, with the old name as an alias | pt-cuda, pt-memsnapshot |
| G16 GQA | partly: mechanism supported; Llama 2 70B's 8 key/value heads not in these sources | gqa |

Totals: 13 supported, 3 partly, 0 wrong, 0 not checkable.
