#!/usr/bin/env python3
"""E-055 secondary measure (not the frozen scorer): strict name matching of each checklist item in the answer text,
the same for N, A, C and the template T2, with a small alias list written before looking at the per-item results.
Recall = share of checklist items whose name or alias appears (whole word, case-insensitive). No partial credit."""
import json, re, statistics
from common import CO, HERE, T2, selected
ALIAS = {"postgresql": ["postgres"], "google cloud platform": ["gcp", "google cloud"], "node.js": ["node", "nodejs"],
         "kubernetes": ["k8s", "gke", "eks"], "amazon web services": ["aws"], "aws": ["amazon web services"],
         "javascript": ["js"], "typescript": ["ts"], "react": ["react.js", "reactjs"], "golang": ["go"], "go": ["golang"],
         "ruby on rails": ["rails"], "rails": ["ruby on rails"], "mongodb": ["mongo"], "next.js": ["nextjs"],
         "elasticsearch": ["elastic"], "amazon s3": ["s3"], "github actions": ["gh actions"]}
def hit(tech, text):
    names = [tech.lower()] + ALIAS.get(tech.lower(), [])
    return any(re.search(r"(?<![A-Za-z0-9])" + re.escape(n) + r"(?![A-Za-z0-9])", text, re.I) for n in names)
res = {}
for cond in "NACT":
    r = {}
    for c in selected():
        items = json.loads((CO / c["slug"] / "checklist.json").read_text())
        f = HERE / "runs" / cond / f"{c['slug']}.md"
        text = T2 if cond == "T" else (f.read_text() if f.exists() else None)
        if text: r[c["slug"]] = sum(hit(x["tech"], text) for x in items) / len(items)
    res[cond] = r
    print(f"{cond}: n={len(r)}  strict recall {statistics.mean(r.values()):.3f}  per company " + " ".join(f"{v:.2f}" for v in r.values()))
for a, b in (("A", "T"), ("N", "T"), ("A", "N"), ("C", "A"), ("C", "T")):
    ks = sorted(set(res[a]) & set(res[b])); d = [res[a][k] - res[b][k] for k in ks]
    print(f"{a}-{b}: {statistics.mean(d):+.3f} over {len(ks)}; {sum(x > 0 for x in d)} up, {sum(x < 0 for x in d)} down")
