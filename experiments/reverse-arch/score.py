#!/usr/bin/env python3
"""E-054 scoring: a fresh Opus 5.5 session per answer, blind to the condition, marks each checklist item and the answer's
named technologies against the postings (design-e054.md). score.py --conds N A C T  |  score.py --summary"""
import argparse, json, re, statistics, sys
from common import CO, HERE, T2, capped, claude, clean, selected, total
PROMPT = ("You are checking a guess about a company's technology stack against the technologies named in the company's own "
          "engineering job postings.\n\nChecklist (from the postings):\n{items}\n\n<postings>\n{postings}\n</postings>\n\n"
          "<answer>\n{answer}\n</answer>\n\nFor each checklist item give a mark: 1 if the answer names that technology (or an "
          "unmistakable other name for it); 0.5 if it names the right kind of thing without the product, or a different product of "
          "that kind (for example \"a relational database\" or \"MySQL\" for PostgreSQL, \"an LLM provider\" for Anthropic); 0 if "
          "absent. Quote the answer for marks above 0. Then list every distinct named technology in the answer, each with "
          "confirmed true if the postings name it, else false. Then list any claim in the answer that the postings contradict in so "
          "many words. Reply with JSON only: {{\"marks\": [{{\"item\": 1, \"mark\": 1, \"quote\": \"...\"}}], \"named\": "
          "[{{\"tech\": \"...\", \"confirmed\": true}}], \"contradictions\": []}}")
def run(conds):
    for cond in conds:
        out = HERE / "runs" / f"score-{cond}"; out.mkdir(parents=True, exist_ok=True)
        for c in selected():
            if total() > 17.5: sys.exit("cost cap reached")  # user raised the cap from $15 to $17.50 (E-055)
            if (out / f"{c['slug']}.json").exists(): continue  # resume
            d = CO / c["slug"]; items = json.loads((d / "checklist.json").read_text())
            post = json.loads((d / "postings.json").read_text())["eng"]
            ans = T2 if cond == "T" else (HERE / "runs" / cond / f"{c['slug']}.md").read_text()
            prompt = PROMPT.format(items="\n".join(f"{i}. {x['tech']}" for i, x in enumerate(items, 1)),
                                   postings=capped(post), answer=ans)
            log = claude(prompt, "claude-opus-5-5", 0.40, timeout=900)
            m = re.search(r"\{.*\}", log.get("result", ""), re.S)
            try: v = json.loads(m.group(0)) if m else None
            except json.JSONDecodeError: v = None
            rec = {"slug": c["slug"], "cond": cond, "verdict": v, "total_cost_usd": log.get("total_cost_usd")}
            (out / f"{c['slug']}.json").write_text(clean(rec))
            print(cond, c["slug"], "ok" if v else "UNPARSED", log.get("total_cost_usd"), flush=True)
def summary():
    res = {}
    for cond in "NACT":
        rows = []
        for f in sorted((HERE / "runs" / f"score-{cond}").glob("*.json")):
            v = json.loads(f.read_text())["verdict"]
            if not v: continue
            n = len(json.loads((CO / f.stem / "checklist.json").read_text()))
            marks = {int(m["item"]): float(m["mark"]) for m in v["marks"]}
            named = v.get("named") or []
            rows.append((f.stem, sum(marks.get(i, 0) for i in range(1, n + 1)) / n, sum(x["confirmed"] for x in named), len(named), len(v.get("contradictions") or [])))
        if rows:
            res[cond] = {r[0]: r[1] for r in rows}
            print(f"{cond}: n={len(rows)}  recall {statistics.mean(r[1] for r in rows):.3f}  named {statistics.mean(r[3] for r in rows):.1f}  "
                  f"confirmed share {sum(r[2] for r in rows) / max(1, sum(r[3] for r in rows)):.2f}  contradictions {sum(r[4] for r in rows)}")
    for a, b in (("A", "T"), ("A", "N"), ("C", "A")):
        if a in res and b in res:
            ks = sorted(set(res[a]) & set(res[b])); diffs = [res[a][k] - res[b][k] for k in ks]
            print(f"{a}-{b}: {statistics.mean(diffs):+.3f} over {len(ks)} companies; per company " + " ".join(f"{x:+.2f}" for x in diffs))
    print(f"total cost ${total():.2f}")
a = argparse.ArgumentParser(); a.add_argument("--conds", nargs="*"); a.add_argument("--summary", action="store_true"); o = a.parse_args()
summary() if o.summary else run(o.conds)
