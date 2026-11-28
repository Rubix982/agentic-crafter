"""Unblind grades and summarise by condition (E-004)."""
import json, pathlib, statistics as st
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
W = {"critical": 2, "important": 1}
key = json.loads((ROOT / "analysis/key.json").read_text())

rows = []        # one per answer
item_hits = defaultdict(lambda: defaultdict(list))  # (brief,item) -> cond -> scores
for gpath in sorted((ROOT / "grades").glob("*.json")):
    g = json.loads(gpath.read_text())
    brief = g["brief"]
    rub = json.loads((ROOT / "rubrics" / f"{brief}.json").read_text())
    weights = {it["id"]: W[it["weight"]] for it in rub["items"]}
    crit = {k for k, w in weights.items() if w == 2}
    rank = {lab: i + 1 for i, lab in enumerate(g["ranking"])}
    for lab, a in g["answers"].items():
        run = key[brief][lab]
        cond = int(run.split("__c")[1][0])
        words = len((ROOT / "runs" / f"{run}.md").read_text().split())
        s = a["items"]
        rec = sum(weights[i] * float(s.get(i, 0)) for i in weights) / sum(weights.values())
        crec = sum(float(s.get(i, 0)) for i in crit) / len(crit)
        rows.append(dict(brief=brief, run=run, cond=cond, recall=rec, crit=crec,
                         prop=a["proportionality"], rank=rank[lab],
                         errors=len(a.get("errors", [])), words=words))
        for i in weights:
            item_hits[(brief, i)][cond].append(float(s.get(i, 0)))

def mean(xs): return sum(xs) / len(xs) if xs else float("nan")

out = []
out.append("## Overall, by condition (n answers)\n")
out.append("| cond | n | weighted recall | critical recall | proportionality (1-5) | mean rank (1=best of 6) | errors/answer | words |")
out.append("|---|---|---|---|---|---|---|---|")
for c in (1, 2, 3):
    r = [x for x in rows if x["cond"] == c]
    out.append(f"| {c} | {len(r)} | {mean([x['recall'] for x in r]):.3f} | {mean([x['crit'] for x in r]):.3f} | "
               f"{mean([x['prop'] for x in r]):.2f} | {mean([x['rank'] for x in r]):.2f} | "
               f"{mean([x['errors'] for x in r]):.2f} | {mean([x['words'] for x in r]):.0f} |")

out.append("\n## Per brief: weighted recall, sample 1 / sample 2 (mean)\n")
out.append("| brief | c1 | c2 | c3 | c2−c1 | c3−c2 |")
out.append("|---|---|---|---|---|---|")
briefs = sorted({x["brief"] for x in rows})
d21, d32 = [], []
for b in briefs:
    cells, m = [], {}
    for c in (1, 2, 3):
        r = sorted([x for x in rows if x["brief"] == b and x["cond"] == c], key=lambda x: x["run"])
        vals = [x["recall"] for x in r]
        m[c] = mean(vals)
        cells.append(" / ".join(f"{v:.2f}" for v in vals) + f" ({m[c]:.2f})")
    d21.append(m[2] - m[1]); d32.append(m[3] - m[2])
    out.append(f"| {b} | {cells[0]} | {cells[1]} | {cells[2]} | {m[2]-m[1]:+.2f} | {m[3]-m[2]:+.2f} |")
out.append(f"\nBriefs where c2 > c1: {sum(d>0 for d in d21)}/{len(d21)}; where c3 > c2: {sum(d>0 for d in d32)}/{len(d32)}")

spread = [abs(a["recall"] - b["recall"]) for br in briefs for c in (1, 2, 3)
          for a, b in [sorted([x for x in rows if x["brief"] == br and x["cond"] == c], key=lambda x: x["run"])]]
out.append(f"Mean |sample1 − sample2| within a cell (noise floor): {mean(spread):.3f}")

out.append("\n## Per brief: proportionality (mean of 2)\n")
out.append("| brief | c1 | c2 | c3 |")
out.append("|---|---|---|---|")
for b in briefs:
    out.append(f"| {b} | " + " | ".join(f"{mean([x['prop'] for x in rows if x['brief']==b and x['cond']==c]):.1f}" for c in (1,2,3)) + " |")

out.append("\n## Rubric items most changed by the cue (mean credit c1 → c2 → c3)\n")
deltas = []
for (b, i), byc in item_hits.items():
    deltas.append((mean(byc[2]) + mean(byc[3]) - 2 * mean(byc[1]), b, i, mean(byc[1]), mean(byc[2]), mean(byc[3])))
deltas.sort(reverse=True)
for d, b, i, c1, c2, c3 in deltas[:12]:
    out.append(f"- {b} {i}: {c1:.2f} → {c2:.2f} → {c3:.2f}")
out.append("\nItems the cue made worse:")
for d, b, i, c1, c2, c3 in sorted(deltas)[:6]:
    out.append(f"- {b} {i}: {c1:.2f} → {c2:.2f} → {c3:.2f}")

text = "\n".join(out)
(ROOT / "analysis/summary.md").write_text(text + "\n")
(ROOT / "analysis/rows.json").write_text(json.dumps(rows, indent=1))
print(text)
