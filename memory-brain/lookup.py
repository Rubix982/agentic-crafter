#!/usr/bin/env python3
"""Memory brain: RAM and CPU in large data jobs, stale data in memory, low-level layout, GPU memory, agent memory, SIMD and branches.

  lookup.py index                one line per card: id | ask
  lookup.py search TEXT...       top cards for a memory or CPU question (BM25)
  lookup.py show ID [ID...]      the whole card, plus where each quote was checked
  lookup.py page DOC             a saved source (the [key] after a quote), if it is on this machine

Sources (web pages and papers) are not shipped; without them, `page` prints the recorded checks from verified.tsv and the URL."""
import math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "sources"
URL = {"gregg-use": "https://www.brendangregg.com/usemethod.html",
       "gregg-cpu": "https://www.brendangregg.com/blog/2017-05-09/cpu-utilization-is-wrong.html",
       "gregg-memflame": "https://www.brendangregg.com/FlameGraphs/memoryflamegraphs.html",
       "cost": "https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf",
       "drepper": "https://www.akkadia.org/drepper/cpumemory.pdf",
       "slotin-cache-lines": "https://en.algorithmica.org/hpc/cpu-cache/cache-lines/",
       "slotin-aos-soa": "https://en.algorithmica.org/hpc/cpu-cache/aos-soa/",
       "slotin-associativity": "https://en.algorithmica.org/hpc/cpu-cache/associativity/",
       "slotin-prefetching": "https://en.algorithmica.org/hpc/cpu-cache/prefetching/",
       "esr-packing": "http://www.catb.org/esr/structure-packing/",
       "kernel-false-sharing": "https://docs.kernel.org/kernel-hacking/false-sharing.html",
       "kernel-cgroup-v2": "https://docs.kernel.org/admin-guide/cgroup-v2.html",
       "go-gc-guide": "https://go.dev/doc/gc-guide",
       "duckdb-memory": "https://duckdb.org/2024/07/09/memory-management.html",
       "spark-tuning": "https://spark.apache.org/docs/latest/tuning.html",
       "pg-resource": "https://www.postgresql.org/docs/current/runtime-config-resource.html",
       "memcache-fb": "https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf",
       "py-datamodel": "https://docs.python.org/3/reference/datamodel.html",
       "zero": "https://arxiv.org/abs/1910.02054", "zero-offload": "https://arxiv.org/abs/2101.06840",
       "fsdp-paper": "https://arxiv.org/abs/2304.11277", "chen-sublinear": "https://arxiv.org/abs/1604.06174",
       "korthikanti": "https://arxiv.org/abs/2205.05198", "flashattention": "https://arxiv.org/abs/2205.14135",
       "mixed-precision": "https://arxiv.org/abs/1710.03740", "llm-int8": "https://arxiv.org/abs/2208.07339",
       "qlora": "https://arxiv.org/abs/2305.14314", "gqa": "https://arxiv.org/abs/2305.13245",
       "pt-cuda": "https://docs.pytorch.org/docs/2.16/notes/cuda.html",
       "pt-memsnapshot": "https://docs.pytorch.org/docs/2.16/torch_cuda_memory.html",
       "pt-amp": "https://docs.pytorch.org/docs/2.16/amp.html",
       "pt-checkpoint": "https://docs.pytorch.org/docs/2.16/utils/checkpoint.html",
       "hf-anatomy": "https://huggingface.co/docs/transformers/model_memory_anatomy",
       "hf-single-gpu": "https://huggingface.co/docs/transformers/perf_train_gpu_one",
       "nvidia-gpu-perf": "https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html",
       "he-brrr": "https://horace.io/brrr_intro.html",
       "lost-middle": "https://arxiv.org/abs/2307.03172",
       "context-rot": "https://www.trychroma.com/research/context-rot",
       "coala": "https://arxiv.org/abs/2309.02427",
       "memgpt": "https://arxiv.org/abs/2310.08560",
       "generative-agents": "https://arxiv.org/abs/2304.03442",
       "mem0": "https://arxiv.org/abs/2504.19413",
       "longmemeval": "https://arxiv.org/abs/2410.10813",
       "locomo": "https://arxiv.org/abs/2402.17753",
       "reflexion": "https://arxiv.org/abs/2303.11366",
       "voyager": "https://arxiv.org/abs/2305.16291",
       "anthropic-context-eng": "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents",
       "anthropic-multiagent": "https://www.anthropic.com/research/multi-agent-research-system",
       "claude-memory-tool": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool",
       "claude-context-editing": "https://platform.claude.com/docs/en/build-with-claude/context-editing",
       "claude-code-memory": "https://code.claude.com/docs/en/memory",
       "slotin-simd": "https://en.algorithmica.org/hpc/simd/",
       "slotin-simd-auto-vectorization": "https://en.algorithmica.org/hpc/simd/auto-vectorization/",
       "slotin-simd-intrinsics": "https://en.algorithmica.org/hpc/simd/intrinsics/",
       "slotin-simd-masking": "https://en.algorithmica.org/hpc/simd/masking/",
       "slotin-simd-reduction": "https://en.algorithmica.org/hpc/simd/reduction/",
       "slotin-pipelining-branching": "https://en.algorithmica.org/hpc/pipelining/branching/",
       "slotin-pipelining-branchless": "https://en.algorithmica.org/hpc/pipelining/branchless/",
       "slotin-pipelining-throughput": "https://en.algorithmica.org/hpc/pipelining/throughput/",
       "slotin-compilation-flags": "https://en.algorithmica.org/hpc/compilation/flags/",
       "slotin-compilation-contracts": "https://en.algorithmica.org/hpc/compilation/contracts/",
       "slotin-compilation-situational": "https://en.algorithmica.org/hpc/compilation/situational/",
       "slotin-compilation-precalc": "https://en.algorithmica.org/hpc/compilation/precalc/",
       "slotin-profiling-noise": "https://en.algorithmica.org/hpc/profiling/noise/",
       "llvm-vectorizers": "https://llvm.org/docs/Vectorizers.html",
       "gcc-optimize-options": "https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html",
       "gcc-developer-options": "https://gcc.gnu.org/onlinedocs/gcc/Developer-Options.html",
       "agner-cpp": "https://www.agner.org/optimize/optimizing_cpp.pdf"}
TEXT = {k: SRC / f"{k}.txt" for k in URL}
STOP = set("the and for with that this from into then than are was were not but its can each when what which who how one get has have had use does done more most less much such some same other just may should would could will".split())

def cards():
    out = {}
    for f in sorted((HERE / "cards").glob("*.md")):
        for block in re.split(r"\n### ", f.read_text())[1:]:
            out[block.split("\n", 1)[0].strip()] = block
    return out

def field(b, name):
    m = re.search(rf"^- {name}: (.+)$", b, re.M)
    return m.group(1).strip() if m else ""

def record():
    f = HERE / "verified.tsv"
    return [l.split("\t") for l in f.read_text().splitlines()[3:] if l and not l.startswith("#")] if f.exists() else []

def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"): print(__doc__); return
    cmd, args, cs = a[1], a[2:], cards()
    if cmd == "index":
        for cid, b in cs.items(): print(f"{cid} | {field(b, 'ask')[:140]}")
    elif cmd == "search":
        words = [w for w in re.findall(r"[a-z][a-z'-]{2,}", " ".join(args).lower()) if w not in STOP]
        low = {c: b.lower() for c, b in cs.items()}; n = len(low); avg = sum(map(len, low.values())) / n
        df = {w: sum(w in t for t in low.values()) for w in set(words)}
        sc = sorted((-sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * t.count(w) * 2.2 / (t.count(w) + 1.2 * (.25 + .75 * len(t) / avg))
                         for w in words if w in t), c) for c, t in low.items())
        for s, c in [x for x in sc if x[0] < 0][:10]: print(f"{c} | {field(cs[c], 'ask')[:140]}")
    elif cmd == "show":
        rec = record()
        for cid in args:
            b = cs.get(cid)
            if not b: print(f"## {cid}: not found (run: lookup.py index)"); continue
            print(f"## {b.rstrip()}")
            for c, src, cited, res, date in rec:
                if c == cid: print(f"checked: {src} {cited}: quote {res} ({date})")
            print()
    elif cmd == "page" and args and args[0] in TEXT:
        if TEXT[args[0]].exists(): print(TEXT[args[0]].read_text()); return
        print(f"--- {args[0]} is not on this machine (sources are not shipped with the skill).\nsource: {URL[args[0]]}")
        for c, s, p, res, date in record():
            if s == args[0]: print(f"{c}: quote {res} (checked {date})")
    else:
        print(__doc__)

if __name__ == "__main__":
    main(sys.argv)
