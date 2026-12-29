## Why it OOMs

This is not a bug: the model's fixed memory needs are far larger than 24 GB. Standard mixed-precision AdamW needs, per parameter:

- bf16 weights: 2 B
- bf16 gradients: 2 B
- fp32 master weights: 4 B
- Adam m and v (fp32): 8 B

That is **16 B/param, about 112 GB for 7B**, before activations. "Pure bf16" (bf16 optimizer states, no master copy) is still 8 B/param, about 56 GB. Weights plus gradients alone are 28 GB.

The OOM usually hits during backward or when the optimizer allocates its states on step 1. Batch size 1 and gradient checkpointing won't fix it, because activations aren't the main problem.

## Options (7B, rough numbers, plus a few GB of activations with checkpointing)

| Approach | GPU memory | Notes |
|---|---|---|
| **LoRA** (frozen bf16 base) | ~16–20 GB | Base 14 GB; adapters and their optimizer state <1 GB. Fits, but tight at long sequences. |
| **QLoRA** (4-bit NF4 base) | ~6–10 GB | Comfortable. Somewhat slower; quality loss vs. LoRA usually small. |
| Full FT + 8-bit Adam | ~42 GB+ | 14 weights + 14 grads + 14 states. Needs a 48 GB card. |
| Full FT, optimizer fused into backward + Adafactor/LOMO | ~16–20 GB | No full gradient buffer, but it's no longer AdamW. Finicky. |
| GaLore (8-bit, per-layer updates) | ~22 GB | Shown training 7B on a 24 GB 4090. Slow, and gradients are low-rank approximations. |
| **DeepSpeed ZeRO-2 + optimizer CPU offload** | ~16–22 GB GPU, ~100+ GB system RAM | Real AdamW. CPU holds master weights and states (12+ B/param). Expect several times slower. |
| ZeRO-3 param offload / ZeRO-Infinity (NVMe) | <10 GB GPU, 120 GB+ RAM or fast NVMe | Runs on almost anything; slowest option. |
| FSDP/ZeRO-3 across N GPUs | ~112/N GB each + activations | E.g., 8×24 GB gives ~14 GB each. Or one 80 GB card with 8-bit Adam. |

## Activation hygiene (needed for most options)

- Turn on gradient checkpointing.
- Use micro-batch 1 with gradient accumulation.
- Use FlashAttention or PyTorch SDPA.
- Watch the logits tensor: sequence × vocab × fp32. With a 128k vocab at 4k tokens, that's ~2 GB per sequence, and the backward pass can double it. Fused or chunked cross-entropy helps.

## What I'd actually do

1. **Start with LoRA**, or QLoRA if you want longer sequences or bigger batches. Target all linear layers (attention and MLP) with rank 16–64. For most instruction or domain tuning, this lands close to full FT.
2. **If you need full-parameter updates** (large domain shift, continued pretraining), rent an 80 GB GPU or a multi-GPU node for a few hours. That's usually cheaper than fighting a 24 GB card.
3. **Use ZeRO-Offload** only if you have ≥128 GB of system RAM and can accept slow steps.

**Sanity check before any run:** parameters × bytes/param gives the fixed memory. If that alone exceeds ~80% of VRAM, no batch-size or checkpointing setting will save you. Change the method or the hardware.