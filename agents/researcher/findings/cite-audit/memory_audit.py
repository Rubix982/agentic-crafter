#!/usr/bin/env python3
"""R-194 to R-197: check every evidence quote on memory-brain cards in its cited saved document (whole document).
Usage: memory_audit.py [RECORD.tsv]      Evidence lines look like:  - "quote" [key]
Text is NFKC-normalised first, so PDF ligatures (the fi in "reflect") match."""
import datetime, pathlib, re, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[4]
CARDS = ROOT / "memory-brain" / "cards"
W = ROOT / "agents/researcher/findings/web-sources/memory/text"
TEXT = {"gregg-use": "gregg-use.txt", "gregg-cpu": "gregg-cpu.txt", "gregg-memflame": "gregg-memflame.txt",
        "cost": "cost.txt", "drepper": "drepper.txt", "slotin-cache-lines": "slotin-cpu-cache-cache-lines.txt",
        "slotin-aos-soa": "slotin-cpu-cache-aos-soa.txt", "slotin-associativity": "slotin-cpu-cache-associativity.txt",
        "slotin-prefetching": "slotin-cpu-cache-prefetching.txt", "esr-packing": "esr-packing.txt",
        "kernel-false-sharing": "kernel-false-sharing.txt", "kernel-cgroup-v2": "kernel-cgroup-v2.txt",
        "go-gc-guide": "go-gc-guide.txt", "duckdb-memory": "duckdb-memory.txt", "spark-tuning": "spark-tuning.txt",
        "pg-resource": "pg-resource.txt", "memcache-fb": "memcache-fb.txt", "py-datamodel": "py-datamodel.txt",
        # batch 2, GPU memory (R-195)
        "zero": "zero.txt", "zero-offload": "zero-offload.txt", "fsdp-paper": "fsdp-paper.txt",
        "chen-sublinear": "chen-sublinear.txt", "korthikanti": "korthikanti.txt", "flashattention": "flashattention.txt",
        "mixed-precision": "mixed-precision.txt", "llm-int8": "llm-int8.txt", "qlora": "qlora.txt", "gqa": "gqa.txt",
        "pt-cuda": "pt-cuda.txt", "pt-memsnapshot": "pt-memsnapshot.txt", "pt-amp": "pt-amp.txt",
        "pt-checkpoint": "pt-checkpoint.txt", "hf-anatomy": "hf-anatomy.txt", "hf-single-gpu": "hf-single-gpu.txt",
        "nvidia-gpu-perf": "nvidia-gpu-perf.txt", "he-brrr": "he-brrr.txt",
        # batch 3, agent memory (R-196)
        "lost-middle": "lost-middle.txt", "context-rot": "context-rot.txt", "coala": "coala.txt", "memgpt": "memgpt.txt", "generative-agents": "generative-agents.txt", "mem0": "mem0.txt", "longmemeval": "longmemeval.txt", "locomo": "locomo.txt", "reflexion": "reflexion.txt", "voyager": "voyager.txt", "anthropic-context-eng": "anthropic-context-eng.txt", "anthropic-multiagent": "anthropic-multiagent.txt", "claude-memory-tool": "claude-memory-tool.txt", "claude-context-editing": "claude-context-editing.txt", "claude-code-memory": "claude-code-memory.txt",
        # batch 4, SIMD, branches, compiler output (R-197)
        "slotin-simd": "slotin-simd.txt", "slotin-simd-auto-vectorization": "slotin-simd-auto-vectorization.txt", "slotin-simd-intrinsics": "slotin-simd-intrinsics.txt", "slotin-simd-masking": "slotin-simd-masking.txt", "slotin-simd-reduction": "slotin-simd-reduction.txt", "slotin-pipelining-branching": "slotin-pipelining-branching.txt", "slotin-pipelining-branchless": "slotin-pipelining-branchless.txt", "slotin-pipelining-throughput": "slotin-pipelining-throughput.txt", "slotin-compilation-flags": "slotin-compilation-flags.txt", "slotin-compilation-contracts": "slotin-compilation-contracts.txt", "slotin-compilation-situational": "slotin-compilation-situational.txt", "slotin-compilation-precalc": "slotin-compilation-precalc.txt", "slotin-profiling-noise": "slotin-profiling-noise.txt", "llvm-vectorizers": "llvm-vectorizers.txt", "gcc-optimize-options": "gcc-optimize-options.txt", "gcc-developer-options": "gcc-developer-options.txt", "agner-cpp": "agner-cpp.txt"}
def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
rows, bad = [], 0
for f in sorted(CARDS.glob("*.md")):
    for block in re.split(r"\n### ", f.read_text())[1:]:
        cid = block.split("\n", 1)[0].strip()
        ev = block.split("\n- evidence:", 1)[1] if "\n- evidence:" in block else ""
        for q, key in re.findall(r'^\s*- "(.+)" \[([a-z0-9-]+)\]\s*$', ev, re.M):
            src = W / TEXT[key]
            found = src.exists() and norm(q) in norm(src.read_text(errors="replace"))
            bad += not found; rows.append((cid, key, "whole document", "in the saved document" if found else "not found"))
            if not found: print("NOT FOUND:", cid, key, q[:80])
today = datetime.date.today().isoformat()
print(f"quotes: {len(rows)}; not found: {bad}")
if len(sys.argv) > 1:
    out = [f"# Written by agents/researcher/findings/cite-audit/memory_audit.py on {today}: where each card's evidence quote",
           "# was found when checked against the cited source. The sources are not shipped; this record is.",
           "card\tsource\tcited\tresult\tchecked"] + ["\t".join(r + (today,)) for r in rows]
    pathlib.Path(sys.argv[1]).write_text("\n".join(out) + "\n"); print("record ->", sys.argv[1])
sys.exit(1 if bad else 0)  # E-089: a failure is an exit code, so tools/check.py can rely on it
