#!/usr/bin/env python3
"""E-061: plain session told the judges' criteria (C) vs the E-060 round-trip designs (R). control.py gen | judge | summary"""
import json, re, statistics, sys
from common import claude, clean
from rt_test import COS, OUT, SPEC, JUDGE, HERE, inputs, final
CRIT = ("\n\nThe design will be judged on whether what gets built first addresses what is most uncertain or most costly to get wrong; whether it keeps the "
        "decisions that prevent serious failures (money, security, legal); whether it is concrete enough to start from; and whether it leaves out what is not needed yet.")
def total():
    return sum((json.loads(f.read_text()).get("total_cost_usd") or 0) for f in OUT.glob("e061-*.json"))
def gen():
    for s in COS:
        f = OUT / f"{s}-C.json"
        if f.exists(): continue
        if total() > 3: sys.exit("E-061 cost cap reached")
        log = claude(inputs(s) + SPEC + CRIT, "claude-opus-5-5", 1.50, ["--tools", ""], timeout=1200)
        f.write_text(clean(log)); (OUT / f"{s}-C.md").write_text(log.get("result", "")); (OUT / f"e061-gen-{s}.json").write_text(json.dumps({"total_cost_usd": log.get("total_cost_usd")}))
        print("gen", s, "C", log.get("total_cost_usd"), log.get("subtype"), flush=True)
def judge():
    for s in COS:
        analysis = f"<company>\n{(HERE / 'runs/business' / f'{s}.md').read_text()}\n</company>"
        (R, rm), (C, cm) = final(s, "R"), final(s, "C")
        for model in ("claude-opus-5-5", "claude-sonnet-5-5"):
            for k, order in enumerate((("R", "C"), ("C", "R")), 1):
                f = OUT / f"e061-judge-{s}-{model}-{k}.json"
                if f.exists(): continue
                if total() > 3: sys.exit("E-061 cost cap reached")
                texts = {"R": R, "C": C}; labels = {"X": order[0], "Y": order[1]}
                log = claude(JUDGE.format(analysis=analysis, x=texts[order[0]], y=texts[order[1]]), model, 0.40, ["--tools", ""], timeout=900)
                mm = re.search(r"\{.*\}", log.get("result", ""), re.S)
                try: v = json.loads(mm.group(0)) if mm else None
                except json.JSONDecodeError: v = None
                f.write_text(clean({"company": s, "model": model, "rep": k, "labels": labels, "verdict": v, "markers_found": {"R": rm, "C": cm},
                                    "words": {"R": len(R.split()), "C": len(C.split())}, "total_cost_usd": log.get("total_cost_usd")}))
                print("judge", s, model, k, "ok" if v else "UNPARSED", log.get("total_cost_usd"), flush=True)
def summary():
    d, wins, rows = [], 0, []
    for f in sorted(OUT.glob("e061-judge-*.json")):
        j = json.loads(f.read_text()); v = j["verdict"]
        if not v: continue
        sc = {j["labels"][k]: x for k, x in v["scores"].items() if k in ("X", "Y")}
        better = v.get("better") or v["scores"].get("better"); d.append(sc["R"] - sc["C"]); wins += j["labels"][better] == "R"
        rows.append(f"{j['company']:9} {j['model']:18} {j['rep']}  R {sc['R']}  C {sc['C']}  better {j['labels'][better]}  words R {j['words']['R']} C {j['words']['C']} | {v['reason'][:160]}")
    print("\n".join(rows)); print(f"R-C mean {statistics.mean(d):+.2f} over {len(d)}; R picked {wins}/{len(d)}; E-061 total ${total():.2f}")
if __name__ == "__main__":
    {"gen": gen, "judge": judge, "summary": summary}[sys.argv[1]]()
