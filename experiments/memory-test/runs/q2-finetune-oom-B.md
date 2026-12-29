**Short answer:** full fine-tuning a 7B model with AdamW can't fit on one 24 GB card, whatever batch size you use. To get it running, either move the optimizer state off the GPU, use more GPUs, or switch to LoRA or QLoRA.

**Why it fails**

AdamW in mixed precision needs about 16 bytes per parameter (ZeRO's count):
- 2 for bf16 weights;
- 2 for bf16 gradients;
- 12 for the fp32 copy of the weights plus AdamW's two running averages.

Hugging Face's count, which includes fp32 gradients, comes to 18. For 7B parameters that is **112–126 GB before any activations**. The bf16 weights and gradients alone are 28 GB, already over 24.

This is a size problem, not fragmentation. Gradient checkpointing, a smaller batch or allocator settings won't fix it. To confirm, print `torch.cuda.memory_allocated()` just before the crash. Or record a snapshot with `torch.cuda.memory._record_memory_history()` and open it at pytorch.org/memory_viz.

Activations come on top. My own estimate, from Korthikanti et al.'s formula, for a Llama-style 7B at 2K tokens and batch 1:
- about 30 GB with nothing done;
- about 9 GB with a fused attention kernel (FlashAttention);
- about 1–2 GB with full gradient checkpointing, which costs roughly 33% more compute.

**Options, with rough memory**

| Option | GPU memory | Host RAM | Cost |
|---|---|---|---|
| **QLoRA** (frozen 4-bit base + LoRA adapters, paged optimizer, checkpointing) | ~6–10 GB (base ≈ 3.5–4 GB) | little | Not full fine-tuning. The paper fine-tuned a 65B model on one 48 GB GPU. Check quality on your own task. |
| **LoRA on the bf16 base** | ~16–20 GB (14 GB frozen weights + small adapters + checkpointed activations) | little | Not full fine-tuning. Sequence length decides whether it fits. |
| **ZeRO-Offload** (DeepSpeed ZeRO-2, optimizer offloaded to CPU) | ~14 GB weights + activations → ~18–22 GB with checkpointing at batch 1 | ~85–112 GB | Real full fine-tuning. Gradients, optimizer state and the AdamW step move to the CPU. The paper trained 13B on one 32 GB V100. Much slower per step (limited by PCIe and the CPU's optimizer step). |
| **ZeRO-3 with parameters offloaded too** | a few GB (one block of layers at a time) | ~130 GB+, or NVMe if RAM is short | Slower still. Use it if ZeRO-Offload's 14 GB of resident weights leaves too little room. |
| **More GPUs** (FSDP / ZeRO-3) | ~112/N GB per GPU + activations: 4×24 GB gives 28 each (no), 8×24 GB gives ~14 each (yes) | — | Sharding costs about 50% more communication. Alternative: one 80 GB card with 8-bit Adam (about 10 B/param ≈ 70 GB) and checkpointing. That is tight, but plausible. |

**On 8-bit Adam:** it cuts the optimizer state from 8 to 2 bytes per parameter. That helps every row in the table, but on its own it doesn't get full fine-tuning under 24 GB.

**Recommendation**
- If you need true full fine-tuning and the machine has ≥128 GB RAM: ZeRO-Offload, with checkpointing and FlashAttention. Measure throughput before committing to a long run.
- Otherwise: LoRA, or QLoRA if you want longer sequences. That is the normal way to tune a 7B model on 24 GB.
- Stay on bf16. Switching to fp16 to save memory gains nothing here, and bf16-pretrained models tend to overflow in fp16.

**Check before you start:** DeepSpeed prints GPU and CPU needs for each offload setting. Run `estimate_zero2_model_states_mem_needs_all_live(model, num_gpus_per_node=1)` (or the `zero3` version) on your actual model.

The activation, LoRA and host-RAM figures are my own estimates. Measure your own peak with `torch.cuda.max_memory_allocated()`.

Sources: Rajbhandari et al., "ZeRO"; Ren et al., "ZeRO-Offload"; Hugging Face, "Model training anatomy"; Korthikanti et al., "Reducing Activation Recomputation"; Dettmers et al., "QLoRA"; PyTorch "CUDA semantics" and "Automatic Mixed Precision" docs.