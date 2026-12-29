# Memory brain, batch 2: GPU memory in training, fine-tuning and serving models

Sources, fetched 2026-12-29 with plain curl, saved in the skill's sources/ folder (not shipped), cited as whole documents; quotes checked by `agents/researcher/findings/cite-audit/memory_audit.py`, results in `verified.tsv`:
- zero: Rajbhandari, Rasley, Ruwase, He, "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models" (SC 2020), https://arxiv.org/abs/1910.02054
- zero-offload: Ren et al., "ZeRO-Offload: Democratizing Billion-Scale Model Training" (USENIX ATC 2021), https://arxiv.org/abs/2101.06840
- fsdp-paper: Zhao et al., "PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel" (VLDB 2023), https://arxiv.org/abs/2304.11277
- chen-sublinear: Chen, Xu, Zhang, Guestrin, "Training Deep Nets with Sublinear Memory Cost" (2016), https://arxiv.org/abs/1604.06174
- korthikanti: Korthikanti et al., "Reducing Activation Recomputation in Large Transformer Models" (2022), https://arxiv.org/abs/2205.05198
- flashattention: Dao, Fu, Ermon, Rudra, Ré, "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness" (NeurIPS 2022), https://arxiv.org/abs/2205.14135
- mixed-precision: Micikevicius et al., "Mixed Precision Training" (ICLR 2018), https://arxiv.org/abs/1710.03740
- llm-int8: Dettmers, Lewis, Belkada, Zettlemoyer, "LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale" (NeurIPS 2022), https://arxiv.org/abs/2208.07339
- qlora: Dettmers, Pagnoni, Holtzman, Zettlemoyer, "QLoRA: Efficient Finetuning of Quantized LLMs" (NeurIPS 2023), https://arxiv.org/abs/2305.14314
- gqa: Ainslie et al., "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints" (EMNLP 2023), https://arxiv.org/abs/2305.13245
- pt-cuda, pt-memsnapshot, pt-amp, pt-checkpoint: PyTorch 2.16 documentation, "CUDA semantics", "Understanding CUDA Memory Usage", "Automatic Mixed Precision", "torch.utils.checkpoint", https://docs.pytorch.org/docs/2.16/
- hf-anatomy: Hugging Face Transformers documentation, "Model training anatomy" (GPU memory usage), https://huggingface.co/docs/transformers/model_memory_anatomy
- hf-single-gpu: Hugging Face Transformers documentation, inference optimization overview (served at the old "Efficient training on a single GPU" address), https://huggingface.co/docs/transformers/perf_train_gpu_one
- nvidia-gpu-perf: NVIDIA, "GPU Performance Background User's Guide", https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html
- he-brrr: Horace He, "Making Deep Learning Go Brrrr From First Principles" (2022), https://horace.io/brrr_intro.html

Recall before reading: experiments/memory-recall/gpu.md (G1–G16). Points marked [inferred] are the card author's. Card IDs start gpumem. so they cannot collide with the system-design brain's gpu.* cards, which cover serving: gpu.memory-per-conversation (KV cache per conversation), gpu.memory-reservation (paged KV memory), gpu.continuous-batching, gpu.conversation-state-reuse (prefix reuse).

### gpumem.where-training-memory-goes
- ask: Before training or fine-tuning a model, how much GPU memory will the model states take (weights, gradients, optimizer states), how much the activations, temporary buffers and fragmentation, and which of these is the one that has to be cut?
- drives: Whether the model fits at all; which fix to reach for (shard, offload, quantise, recompute, smaller batch); which GPU to rent.
- branches:
  - model states with Adam in mixed precision -> 16 bytes per parameter: 2 for fp16 weights, 2 for fp16 gradients, 12 for the fp32 copy of the weights, momentum and variance; a 1.5B-parameter GPT-2 needs at least 24 GB for model states though its fp16 weights are 3 GB (zero).
  - the count depends on the setup -> Hugging Face's anatomy counts fp32 gradients (4 bytes) and two copies of the weights (6 bytes) besides Adam's 8, which is 18 bytes per parameter; a quantised 8-bit Adam cuts the optimizer's 8 bytes to 2 (hf-anatomy). [inferred] Plan on 16–18 bytes per parameter before activations, and check your framework's own accounting.
  - activations -> grow with batch size and sequence length: the same GPT-2 at sequence length 1K and batch 32 needs about 60 GB of activations, about 8 GB with checkpointing (zero); see gpumem.activations-and-recompute.
  - temporary buffers -> fused gradient buffers for all-reduce or norm computation: a flattened fp32 buffer for 1.5B parameters is 6 GB (zero).
  - fragmentation -> allocations can fail with over 30% of memory still free (zero); see gpumem.allocator-and-oom.
  - in every case -> [inferred] work out the model-state figure first; if it alone exceeds one GPU, no batch-size or activation trick will make it fit: shard, offload or quantise (gpumem.shard-or-offload, gpumem.shrink-the-weights).
- skip when: [inferred] Inference only on a model that already fits; see gpumem.shrink-the-weights and the system-design brain's serving cards.
- story: ZeRO's opening question: a 1.5B-parameter GPT-2 has 3 GB of fp16 weights, yet it could not be trained on a single 32 GB GPU with TensorFlow or PyTorch; "where all the memory goes" is model states and residual states (zero).
- source: Rajbhandari et al., "ZeRO" [zero]; Hugging Face, "Model training anatomy" [hf-anatomy]
- evidence:
  - "In total, this results in 2Ψ + 2Ψ + KΨ = 16Ψ bytes of memory requirement." [zero]
  - "For a model such as GPT-2 with 1.5 Billion parameters, this leads to a memory requirement of at least 24 GB, which is significantly higher than the meager 3 GB" [zero]
  - "This would reduce the activation memory consumption of this model to about 8 GB." [zero]
  - "resulting in out of memory issue with over 30% of memory still available in some extreme cases." [zero]
  - "That’s an additional 8 bytes per parameter." [hf-anatomy]
  - "This is kept in fp32 so that’s 4 bytes per parameter." [hf-anatomy]
  - "You could use a different optimizer like a quantized version of Adam from bitsandbytes to compress it to 2 bytes per parameter." [hf-anatomy]

### gpumem.activations-and-recompute
- ask: When activations are what runs out (long sequences, large batches, deep models), which ones are stored and which recomputed in the backward pass, and what does that cost in training time?
- drives: Whether and where to checkpoint; full or selective recomputation; micro-batch size and gradient accumulation; whether a fused attention kernel removes the problem.
- branches:
  - full checkpointing -> keep a subset of activations and recompute the rest during the backward pass; Chen et al. show O(√n) memory for an n-layer network for the cost of one extra forward pass per mini-batch, and cut a 1,000-layer ResNet from 48 GB to 7 GB (chen-sublinear); ZeRO puts the overhead at about 33% (zero). In PyTorch it is torch.utils.checkpoint, which trades compute for memory (pt-checkpoint).
  - for transformers -> activation memory per layer is about sbh(34 + 5as/h) bytes (s sequence, b micro-batch, h hidden size, a heads); the 5as/h part (attention scores, softmax, dropout, attention over V) is large but cheap to recompute, so recompute only it: with sequence parallelism, activation memory falls 5x and the recomputation overhead falls by over 90%, 2% against 36% for full recomputation at 530B and 1T parameters (korthikanti).
  - if attention scores dominate -> a fused attention kernel that never stores the N×N matrix removes that term (gpumem.attention-io).
  - if one batch does not fit -> accumulate gradients over several micro-batches and step the optimizer once, simulating the larger batch (hf-anatomy).
- skip when: [inferred] Model states, not activations, are what exceed memory (checkpointing will not help); or memory is ample and time is the constraint.
- story: Korthikanti et al. trained a 530B-parameter GPT-3-style model on 2,240 A100 GPUs at 54.2% model FLOPs utilisation, 29% faster than the 42.1% they reached with full recomputation (korthikanti).
- source: Chen et al., "Training Deep Nets with Sublinear Memory Cost" [chen-sublinear]; Korthikanti et al., "Reducing Activation Recomputation in Large Transformer Models" [korthikanti]
- evidence:
  - "with only the computational cost of an extra forward pass per mini-batch" [chen-sublinear]
  - "can reduce the memory cost of a 1,000-layer deep residual network from 48G to 7G on ImageNet" [chen-sublinear]
  - "at the expense of 33% re-computation overhead" [zero]
  - "Activation checkpointing is a technique that trades compute for memory." [pt-checkpoint]
  - "show that our method reduces activation memory by 5×, while reducing execution time overhead from activation recomputation by over 90%." [korthikanti]
  - "These operations generally have large input sizes and thus large activations, however, the number of floating-point operations (FLOPs) per input element is very low." [korthikanti]
  - "For the 530B and 1T cases, the overhead is just 2%, compared to 36% overhead for full recompute." [korthikanti]
  - "See the Gradient accumulation guide to learn how to simulate training on a larger effective batch size without running out of GPU memory." [hf-anatomy]

### gpumem.shard-or-offload
- ask: When the model states do not fit on one GPU, should they be split across the data-parallel GPUs (ZeRO stages, FSDP), moved to CPU memory, or both, and what does each step cost in communication?
- drives: ZeRO stage or FSDP sharding strategy; size of FSDP units; hybrid sharding across nodes; CPU offload on a single GPU.
- branches:
  - ZeRO stage 1 (optimizer states) -> about 4x less memory, same communication as data parallelism; stage 2 (plus gradients) about 8x, same communication; stage 3 (plus parameters) reduction linear in the number of GPUs, 64x on 64, for about 50% more communication (zero).
  - FSDP -> PyTorch's design, motivated by ZeRO: each unit's parameters are gathered just before its forward or backward computation and discarded afterwards, gradients are reduce-scattered, and only one unit is whole at a time, so the unit size sets the peak (fsdp-paper).
  - across nodes -> hybrid sharding shards within a group of GPUs and replicates across groups, to keep the heavy traffic on fast links inside a node (fsdp-paper).
  - one GPU, not enough memory -> ZeRO-Offload keeps parameters and the forward and backward passes on the GPU and moves gradients, optimizer states and the optimizer step to the CPU: 13B parameters trained on one V100 at 40 TFLOPS, against about 1.2-1.4B with PyTorch alone (zero-offload).
  - in every case -> [inferred] each step trades memory for communication or PCIe traffic; measure throughput after each change, and stop at the lowest stage that fits.
- skip when: [inferred] The model states fit one GPU with room for activations; plain data parallelism is simpler and faster.
- story: ZeRO-Offload's claim: models of over 13 billion parameters on a single GPU, ten times what PyTorch alone could train, without changing the model (zero-offload).
- source: Rajbhandari et al., "ZeRO" [zero]; Zhao et al., "PyTorch FSDP" [fsdp-paper]; Ren et al., "ZeRO-Offload" [zero-offload]
- evidence:
  - "For example, splitting across 64 GPUs (Nd = 64) will yield a 64x memory reduction. There is a modest 50% increase in communication volume." [zero]
  - "The FSDP algorithm is motivated by the ZeroRedundancyOptimizer [27, 28] technique from DeepSpeed" [fsdp-paper]
  - "The sharded parameters are communicated and recovered on-demand before computations, and then they are immediately discarded afterwards." [fsdp-paper]
  - "Therefore, during the entire forward pass, FSDP only needs to fully materialize one unit at a time, while all other units can stay sharded." [fsdp-paper]
  - "Hybrid sharding can take advantage of datacenter locality" [fsdp-paper]
  - "we must offload the gradients, optimizer states and optimizer computation to CPU, while keeping the parameters and forward and backward computation on GPU" [zero-offload]
  - "It can train models with over 13 billion parameters on a single GPU, a 10x increase in size compared to popular framework such as PyTorch" [zero-offload]

### gpumem.precision
- ask: Which number formats hold the weights, gradients, activations and optimizer state, what keeps small gradients from vanishing in fp16, and will a model pretrained in bf16 survive fine-tuning in fp16?
- drives: fp16 or bf16 autocast; loss scaling; the fp32 master copy; precision of optimizer state.
- branches:
  - fp16 mixed precision -> compute in fp16, halving storage and bandwidth, keep an fp32 master copy of the weights for the update, and scale the loss so small gradients do not become zero; in Micikevicius et al.'s example about 5% of weight gradients had exponents below −24 and would vanish in fp16 (mixed-precision).
  - in PyTorch -> autocast with a GradScaler; gradients must be unscaled before the optimizer step so the scale does not act as a learning rate (pt-amp).
  - fine-tuning a bf16-pretrained model in fp16 -> most such models do not fit fp16's range (maximum 65504): gradients overflow rather than underflow, the loss turns to NaN, and the scaler may drop below 1 (pt-amp). [inferred] Fine-tune in bf16 where the hardware supports it.
  - the master copy's cost -> it adds 50% to weight memory, but activations usually dominate training memory, so the total grows much less (mixed-precision).
  - optimizer state -> 8-bit Adam cuts it from 8 to 2 bytes per parameter (hf-anatomy).
- skip when: [inferred] Inference only (no gradients or optimizer); see gpumem.shrink-the-weights.
- story: In Micikevicius et al.'s Mandarin speech model, updating fp16 weights directly cost 80% relative accuracy, while updating an fp32 master copy matched fp32 training (mixed-precision).
- source: Micikevicius et al., "Mixed Precision Training" [mixed-precision]; PyTorch, "Automatic Mixed Precision" [pt-amp]
- evidence:
  - "maintaining a master copy of weights in FP32, loss-scaling that minimizes gradient values becoming zeros" [mixed-precision]
  - "We can see in Figure 2b that approximately 5% of weight gradient values have exponents smaller than −24." [mixed-precision]
  - "while updating FP16 weights results in 80% relative accuracy loss." [mixed-precision]
  - "Each parameter’s gradient (.grad attribute) should be unscaled before the optimizer updates the parameters, so the scale factor does not interfere with the learning rate." [pt-amp]
  - "most bf16-pretrained models cannot operate in the fp16 numerical range of max 65504 and will cause gradients to overflow instead of underflow." [pt-amp]

### gpumem.shrink-the-weights
- ask: For inference or fine-tuning, how many bytes does each weight take, can the weights be quantised to 8 or 4 bits without losing quality on this task, and how many key/value heads does the model keep for its cache?
- drives: Which GPU a model fits on; int8 or 4-bit loading; QLoRA for fine-tuning; whether a model with grouped-query attention is worth choosing or uptraining.
- branches:
  - first -> [inferred] weights take parameters × bytes: a 7B model is about 14 GB in bf16, 7 GB in int8 and 3.5 GB in 4-bit, before the KV cache and activations.
  - 8-bit -> plain int8 breaks down from about 6.7B parameters, where large outlier features emerge in every layer; LLM.int8() keeps the outlier dimensions in 16-bit while over 99.9% of values are multiplied in 8-bit, with no loss up to 175B (llm-int8).
  - 8-bit on small models -> the quantisation overhead makes it slower than fp16 below 6.7B parameters, and such models usually fit anyway (llm-int8).
  - fine-tuning a large model on one GPU -> QLoRA: the frozen base model in 4-bit NormalFloat, double quantisation of the quantisation constants (about 0.37 bits per parameter saved, about 3 GB on a 65B model), and paged optimizers on NVIDIA unified memory to absorb checkpointing spikes; a 65B fine-tune goes from over 780 GB to under 48 GB (qlora).
  - the KV cache at serving -> decoding is bottlenecked by loading weights and every key and value at each step; multi-query attention (one KV head) speeds it up but can hurt quality and stability; grouped-query attention shares one KV head per group of query heads, reaching quality close to full multi-head attention at close to multi-query speed, and existing checkpoints can be uptrained with about 5% of the original pre-training compute (gqa). Per-conversation cache sizing: gpu.memory-per-conversation (system design).
  - in every case -> [inferred] measure quality on your own task after quantising; the papers' "no degradation" is on their benchmarks.
- skip when: [inferred] The model fits in its native precision with room for the batch and context you need.
- story: QLoRA's Guanaco 65B was fine-tuned on a single 48 GB GPU, where regular 16-bit fine-tuning of LLaMA 65B needs more than 780 GB (qlora).
- source: Dettmers et al., "LLM.int8()" [llm-int8]; Dettmers et al., "QLoRA" [qlora]; Ainslie et al., "GQA" [gqa]
- evidence:
  - "magnitude outlier features that ruin quantization precision once they emerge in all transformer layers starting at scales of 6.7B parameters." [llm-int8]
  - "which isolates the outlier feature dimensions into a 16-bit matrix multiplication while still more than 99.9% of values are multiplied in 8-bit." [llm-int8]
  - "quantization overhead can slow inference for models with less than 6.7B parameters, as compared to a FP16 baseline." [llm-int8]
  - "reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU" [qlora]
  - "of about 0.37 bits per parameter (approximately 3 GB for a 65B model)." [qlora]
  - "using NVIDIA unified memory to avoid the gradient checkpointing memory spikes that occur when" [qlora]
  - "However, multi-query attention (MQA) can lead to quality degradation and training instability" [gqa]
  - "We show that uptrained GQA achieves quality close to multi-head attention with comparable speed to MQA." [gqa]

### gpumem.attention-io
- ask: For long sequences, does the attention implementation write the whole N×N score matrix to GPU memory and read it back, or tile the work through on-chip SRAM so memory grows linearly with sequence length?
- drives: Which attention backend to load; the longest context that fits; whether an "efficient attention" variant will actually run faster.
- branches:
  - the hierarchy -> on an A100, on-chip SRAM is about 20 MB at 19 TB/s and HBM 40 GB at 1.5 TB/s; attention is limited by moving data between them, not by arithmetic (flashattention).
  - standard attention -> writes and rereads the N×N matrix in HBM, so memory is quadratic in sequence length (flashattention).
  - FlashAttention -> tiles Q, K and V through SRAM, never materialises the N×N matrix and recomputes in the backward pass: more FLOPs, yet up to 7.6x faster attention on GPT-2 and memory linear in sequence length; end to end, 15% faster BERT-large and 3x faster GPT-2 training (flashattention).
  - approximate attention -> cuts FLOPs to linear or near-linear but often shows no wall-clock speed-up, because it ignores memory access (flashattention).
  - in practice -> load the framework's fused attention backend rather than writing attention by hand; in Transformers, attn_implementation selects it (hf-single-gpu).
- skip when: [inferred] Short sequences where the N×N matrix is small next to the rest of the layer.
- story: Dao et al.'s argument: the missing principle in faster attention was IO-awareness, counting reads and writes between memory levels rather than FLOPs (flashattention).
- source: Dao et al., "FlashAttention" [flashattention]
- evidence:
  - "HBM: 1.5 TB/s (40 GB)" [flashattention]
  - "SRAM: 19 TB/s (20 MB)" [flashattention]
  - "Our main goal is to avoid reading and writing the attention matrix to and from HBM." [flashattention]
  - "Even with the increased FLOPs due to recomputation, our algorithm both runs faster (up to 7.6x on GPT-2 [67], Figure 1 right) and uses less memory—linear" [flashattention]
  - "Although these methods reduce the compute requirements to linear or near-linear in sequence length, many of them do not display wall-clock speedup against standard attention" [flashattention]
  - "For example, FlashAttention tiles attention computations and avoids large intermediate tensors to reduce memory footprint." [hf-single-gpu]

### gpumem.compute-memory-or-overhead
- ask: Is this GPU workload limited by arithmetic, by memory bandwidth, or by overhead (the Python interpreter, framework dispatch, kernel launches), and does the planned fix match the limit?
- drives: Whether to fuse operations, raise the batch size, compile the model, shrink the weights, or buy a faster GPU.
- branches:
  - compare arithmetic intensity (FLOPs per byte moved) with the GPU's ops:byte ratio -> a V100's ratio is between 40 and 139 depending on whether data comes from on-chip or off-chip memory; below it the operation is memory-limited (nvidia-gpu-perf).
  - typical intensities -> a linear layer at batch 512 is about 315 FLOPs per byte (math-limited), the same layer at batch 1 about 1 (memory-limited); ReLU 0.25 and layer norm under 10; elementwise operations are memory-limited (nvidia-gpu-perf).
  - memory-limited chains of small operations -> fuse them so intermediate results are not written out and read back; operator fusion is the most important optimisation in deep-learning compilers (he-brrr).
  - token-by-token decoding -> every step loads the weights and all cached keys and values (gqa), and a batch-of-one linear layer is memory-limited (nvidia-gpu-perf): batch requests (gpu.continuous-batching, system design) and shrink weights and KV heads (gpumem.shrink-the-weights).
  - overhead -> if doubling the batch raises runtime by only about 10%, the work is overhead-bound: the GPU waits for Python and the framework; nvidia-smi's GPU-Util shows the share of time a kernel is running (he-brrr). [inferred] Larger batches, torch.compile or CUDA graphs help; faster GPUs do not.
  - in every case -> [inferred] the GPU counterpart of mem.which-resource: a busy-looking GPU says nothing about which of the three limits applies.
- skip when: [inferred] The job is fast enough; or it is plainly one large matrix multiplication.
- story: He's factory analogy: compute is the factory, memory bandwidth the shipping to and from the warehouse, overhead the instructions; an A100 can do 312 TFLOPS while Python manages about 32 million additions a second (he-brrr).
- source: NVIDIA, "GPU Performance Background User's Guide" [nvidia-gpu-perf]; Horace He, "Making Deep Learning Go Brrrr" [he-brrr]
- evidence:
  - "giving it a ops:byte ratio between 40 and 139, depending on the source of an operation’s data (on-chip or off-chip memory)." [nvidia-gpu-perf]
  - "For example, a fully-connected layer applied to a single vector (a tensor for a mini-batch of size 1)) is memory limited." [nvidia-gpu-perf]
  - "These layers tend to be memory-limited, as they perform few operations per byte accessed." [nvidia-gpu-perf]
  - "This is operator fusion - the most important optimization in deep learning compilers." [he-brrr]
  - "For example, if you double your batch size but your runtime only increases by 10%, you're likely overhead bound." [he-brrr]
  - "Autoregressive decoder inference is a severe bottleneck for Transformer models due to the memory bandwidth overhead from loading decoder weights and all attention keys and values at every decoding step" [gqa]

### gpumem.allocator-and-oom
- ask: When PyTorch reports CUDA out of memory, how much is held by live tensors, how much is cached by the allocator or lost to fragmentation, and what does nvidia-smi actually show?
- drives: Which numbers to read; whether to change the allocator's settings; whether the error is a size problem or a growth problem.
- branches:
  - reading the numbers -> PyTorch caches freed memory, so nvidia-smi shows it as used; memory_allocated() is what tensors hold, memory_reserved() what the allocator holds; empty_cache() hands cached memory to other programs but frees no tensors, so it never gives PyTorch itself more room (pt-cuda).
  - to see where memory went -> record a snapshot with torch.cuda.memory._record_memory_history() and _dump_snapshot(), then open it in the viewer at pytorch.org/memory_viz (pt-memsnapshot).
  - out of memory with memory free -> fragmentation: when sizes change between iterations (batched inference with varying batch size), each layer can leave unusable slivers, 50 or more times over in a deep model; set expandable_segments:True in PYTORCH_ALLOC_CONF (PYTORCH_CUDA_ALLOC_CONF is now an alias), or max_split_size_mb for borderline workloads (pt-cuda); ZeRO saw failures with over 30% free (zero).
  - out of memory after many steps -> [inferred] growth, not size: tensors kept alive across steps (a loss accumulated with its graph, a list of outputs); compare snapshots over time, as for CPU memory (mem.growth-or-leak).
- skip when: [inferred] The arithmetic already shows the model states alone exceed the GPU (gpumem.where-training-memory-goes); allocator settings cannot fix that.
- story: PyTorch's own example: a batched-inference job whose batch size moves between N and N + 1 fills each layer's segments imperfectly, and in a model 50+ layers deep the slivers add up until a new allocation fails (pt-cuda).
- source: PyTorch, "CUDA semantics" [pt-cuda]; PyTorch, "Understanding CUDA Memory Usage" [pt-memsnapshot]
- evidence:
  - "However, the unused memory managed by the allocator will still show as if used in nvidia-smi." [pt-cuda]
  - "However, the occupied GPU memory by tensors will not be freed so it can not increase the amount of GPU memory available for PyTorch." [pt-cuda]
  - "With models 50+ layers deep, this pattern might repeat 50+ times creating many slivers." [pt-cuda]
  - "PYTORCH_CUDA_ALLOC_CONF is its alias and is provided only for backward compatibility." [pt-cuda]
  - "This can reduce fragmentation and may allow some borderline workloads to complete without running out of memory." [pt-cuda]
  - "The generated snapshots can then be drag and dropped onto the interactiver viewer hosted at pytorch.org/memory_viz" [pt-memsnapshot]
