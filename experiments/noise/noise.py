#!/usr/bin/env python3
"""E-079 (T-042): how big a difference can the blind-judge tests see?

For each saved set of three-way judgments (plain A, placebo P, a third condition X), the per-judgment difference
d = score(X) - score(A) is split into three sources of noise:
  - order: the same item and sample judged twice with the labels rotated (rep 1 vs rep 2);
  - sample: a second, independent answer to the same item (sample 1 vs sample 2), where a design has one;
  - item: real differences between requests, which is what generalising to new requests has to average over.
The standard error of the mean difference is taken over items (the unit a claim generalises across), and the
smallest detectable difference at 80% power, two-sided 5%, is 2.8 x that standard error.
For a comparison of two conditions judged in separate sets against the same plain answers (E-068's C vs D),
the standard error of their difference is about sqrt(2) times one set's.

  noise.py            the table for every saved set, then projections
"""
import json, math, pathlib, statistics as st
ROOT = pathlib.Path(__file__).resolve().parents[2] / "experiments"
SETS = [  # (label, folder, condition X, baseline)
    ("E-050 code B", "code-judge/runs/judge-B", "B", "A"),
    ("E-050 code C", "code-judge/runs/judge-C", "C", "A"),
    ("E-068 code D", "code-judge/runs/judge-D", "D", "A"),
    ("E-047 system design B", "sd-judge/runs/judge-B", "B", "A"),
    ("E-047 system design C", "sd-judge/runs/judge-C", "C", "A"),
    ("E-036 company B", "company-test/runs/judge", "B", "A"),
    ("E-046 company C", "company-test/runs/judge-C", "C", "A"),
    ("E-077 company B + sources", "source-dates/runs", "B", "A"),
    ("E-051 code, Opus", "public-briefs/runs/code/judge-claude-opus-5-5", "C", "A"),
    ("E-051 code, Sonnet", "public-briefs/runs/code/judge-claude-sonnet-5-5", "C", "A"),
    ("E-051 system, Opus", "public-briefs/runs/system/judge-claude-opus-5-5", "C", "A"),
    ("E-051 system, Sonnet", "public-briefs/runs/system/judge-claude-sonnet-5-5", "C", "A"),
    ("E-051 company, Opus", "public-briefs/runs/company/judge-claude-opus-5-5", "C", "A"),
    ("E-051 company, Sonnet", "public-briefs/runs/company/judge-claude-sonnet-5-5", "C", "A"),
    ("E-069 code S, Opus", "public-briefs/runs/code/judge-claude-opus-5-5-S", "S", "A"),
    ("E-069 code S, Sonnet", "public-briefs/runs/code/judge-claude-sonnet-5-5-S", "S", "A"),
]


def load(folder, x, a):
    rows = []
    for f in sorted((ROOT / folder).glob("*.json")):
        if f.stem.endswith("-dry"): continue
        r = json.loads(f.read_text()); v = r.get("verdict")
        if not v or "scores" not in v: continue
        inv = {c: L for L, c in r["labels"].items()}
        if x not in inv or a not in inv: continue
        try: d = float(v["scores"][inv[x]]) - float(v["scores"][inv[a]])
        except (KeyError, TypeError, ValueError): continue
        rows.append((str(r.get("brief", r.get("id"))), int(r.get("sample", 1)), int(r.get("rep", 1)), d))
    return rows


def components(rows):
    cells = {}
    for item, s, rep, d in rows: cells.setdefault((item, s), []).append(d)
    pairs = [v for v in cells.values() if len(v) == 2]
    var_order = st.mean([(v[0] - v[1]) ** 2 / 2 for v in pairs]) if pairs else float("nan")
    by_item = {}
    for (item, s), v in cells.items(): by_item.setdefault(item, []).append(st.mean(v))
    samples = [v for v in by_item.values() if len(v) >= 2]
    K = st.mean(len(v) for v in cells.values())
    if samples:  # spread of sample means within an item, less the order noise each mean carries
        var_sample = max(0.0, st.mean(st.variance(v) for v in samples) - var_order / K)
    else:
        var_sample = float("nan")
    item_means = [st.mean(v) for v in by_item.values()]
    I = len(item_means); J = st.mean(len(v) for v in by_item.values())
    se = st.stdev(item_means) / math.sqrt(I)
    var_item = max(0.0, st.variance(item_means) - (0 if math.isnan(var_sample) else var_sample) / J - var_order / (J * K))
    return dict(n=len(rows), I=I, J=J, K=K, mean=st.mean(d for *_, d in rows), se=se, mde=2.8 * se,
                order=var_order, sample=var_sample, item=var_item)


def project(c, I, J, K, compare=False):
    vs = 0.0 if math.isnan(c["sample"]) else c["sample"]
    se = math.sqrt(c["item"] / I + vs / (I * J) + c["order"] / (I * J * K))
    return 2.8 * se * (math.sqrt(2) if compare else 1)


if __name__ == "__main__":
    print(f"{'set':28} {'n':>3} {'items':>5} {'X-A':>6} {'SE':>5} {'detect':>6} | variance: item  sample  order")
    comps = []
    for label, folder, x, a in SETS:
        rows = load(folder, x, a)
        if len(rows) < 4: print(f"{label:28} (no data)"); continue
        c = components(rows); comps.append((label, c))
        smp = "  -  " if math.isnan(c["sample"]) else f"{c['sample']:5.2f}"
        print(f"{label:28} {c['n']:3d} {c['I']:5d} {c['mean']:+6.2f} {c['se']:5.2f} {c['mde']:6.2f} |          {c['item']:5.2f}  {smp}  {c['order']:5.2f}")
    with_samples = [c for _, c in comps if not math.isnan(c["sample"])]
    pooled = {k: st.mean(c[k] for c in with_samples) for k in ("item", "sample", "order")}
    print("\npooled over sets with two samples:", {k: round(v, 2) for k, v in pooled.items()})
    print("\nsmallest detectable difference (80% power, 5%), pooled variance, X vs plain | two conditions vs each other:")
    for I, J, K in ((6, 2, 2), (6, 2, 4), (8, 1, 2), (8, 1, 4), (8, 2, 2), (12, 2, 2), (20, 1, 2), (20, 1, 4), (20, 2, 2), (40, 1, 2), (60, 1, 2), (100, 1, 2), (300, 1, 2)):
        print(f"  {I:3d} items x {J} samples x {K} orders ({I * J * K:4d} judgments): {project(pooled, I, J, K):4.2f} | {project(pooled, I, J, K, True):4.2f}")
