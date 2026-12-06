#!/usr/bin/env python3
"""E-074 (T-039): E-060/E-061's pairwise judge, word for word, with one clause on readability added to its criteria.
For co5 and co9, R against P and R against C, Opus 5.5 and Sonnet 5.5, both orders: 16 judgments. Verdicts in runs/
(gitignored: the reasons discuss company designs). Stops before a call once the total passes $2.
  run.py            run the judgments
  run.py --score    agreement with the user's E-067 outcomes, before (E-060/E-061 verdicts) and after"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/reverse-arch"))
from rt_test import JUDGE, final, OUT as OLD  # OLD: E-060/E-061 verdicts
from common import claude
OLD_CLAUSE = "and whether it leaves out what is not needed yet."
NEW_CLAUSE = ("whether it leaves out what is not needed yet; and whether it is easy to read: it says what the product is and for whom "
              "before the details, in plain words, at a pace the team can follow.")
JUDGE2 = JUDGE.replace(OLD_CLAUSE, NEW_CLAUSE)
COS = ["wonderly", "webflow"]
USER = {("wonderly", "P"): False, ("wonderly", "C"): False, ("webflow", "P"): True, ("webflow", "C"): True}  # did the user pick R? (E-067)
MODELS = ("claude-opus-5-5", "claude-sonnet-5-5")
RUNS = HERE / "runs"

def run():
    RUNS.mkdir(exist_ok=True)
    spent = lambda: sum(json.loads(f.read_text()).get("cost") or 0 for f in RUNS.glob("*.json"))
    for s in COS:
        analysis = f"<company>\n{(ROOT / 'experiments/reverse-arch/runs/business' / f'{s}.md').read_text()}\n</company>"
        R = final(s, "R")[0]
        for other in ("P", "C"):
            O = final(s, other)[0]
            for model in MODELS:
                for k, order in enumerate((("R", other), (other, "R")), 1):
                    f = RUNS / f"{s}-R{other}-{model}-{k}.json"
                    if f.exists(): continue
                    if spent() > 2.0: sys.exit("stop: total passed $2")
                    texts = {"R": R, other: O}; labels = {"X": order[0], "Y": order[1]}
                    log = claude(JUDGE2.format(analysis=analysis, x=texts[order[0]], y=texts[order[1]]), model, 0.40, ["--tools", ""], timeout=900)
                    m = re.search(r"\{.*\}", log.get("result", ""), re.S)
                    try: v = json.loads(m.group(0)) if m else None
                    except json.JSONDecodeError: v = None
                    f.write_text(json.dumps({"labels": labels, "verdict": v, "cost": log.get("total_cost_usd"), "raw": log.get("result", "")[:3000]}, indent=1))
                    print(f.name, v and labels.get(v.get("better")), log.get("total_cost_usd"), flush=True)

def picks_r(rec):
    v = rec.get("verdict") or {}
    return bool(v) and rec["labels"].get(v.get("better")) == "R"

def score():
    for name, files in (("before (E-060/E-061)", lambda s, o: sorted(OLD.glob(f"{'judge' if o == 'P' else 'e061-judge'}-{s}-claude-*.json"))),
                        ("after (+ readability)", lambda s, o: sorted(RUNS.glob(f"{s}-R{o}-claude-*.json")))):
        agree, n, cost = 0, 0, 0.0
        for s in COS:
            for o in ("P", "C"):
                recs = [json.loads(f.read_text()) for f in files(s, o)]
                r = sum(picks_r(x) for x in recs); a = sum(picks_r(x) == USER[(s, o)] for x in recs)
                agree += a; n += len(recs); cost += sum(x.get("cost") or 0 for x in recs)
                print(f"{name:22} {s:8} R vs {o}: R picked {r} of {len(recs)}; agrees with the user in {a}")
        print(f"{name:22} agreement {agree} of {n}" + (f"; cost ${cost:.2f}" if "after" in name else ""))

if __name__ == "__main__":
    score() if "--score" in sys.argv else run()
