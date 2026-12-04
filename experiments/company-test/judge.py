#!/usr/bin/env python3
"""E-036: blind quality judging. For each brief and sample, a fresh `claude -p --bare` session sees the brief and the
three answers (plain, placebo, brain) as X, Y, Z in a seeded random order, scores each 1-10 and picks the best.
Each brief and sample is judged twice, the second time with the order rotated by one, so every answer changes position.

  judge.py --samples 1,2 [--model claude-opus-5-5] [--budget 0.5] [--dry-run]
  judge.py --summary            summarise runs/judge/*.json by condition
Answer folders: sample 1 = runs/<cond>/, sample k = runs/<cond>-s<k>/."""
import argparse, json, pathlib, random, re, statistics, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "runs" / "judge"
CONDS = ["A", "P", "B"]
PROMPT = """You are judging advice given to a startup founder. Below are the founder's question and three answers, labelled X, Y and Z, in random order.

Judge which answer would help this founder most: correct, specific to their situation, actionable, and likely to lead them to a better decision. Judge the advice itself. Do not reward citations, book titles, page numbers or named companies for their own sake; credit them only where they change what the founder should do. Penalise errors, padding and advice that does not fit the situation.

Reply with JSON only, in this form: {{"scores": {{"X": <1-10>, "Y": <1-10>, "Z": <1-10>}}, "best": "<X|Y|Z>", "reason": "<one sentence>"}}

FOUNDER'S QUESTION:
{brief}

ANSWER X:
{X}

ANSWER Y:
{Y}

ANSWER Z:
{Z}
"""

def folder(cond, k):
    return HERE / "runs" / (cond if k == 1 else f"{cond}-s{k}")

def run(o):
    briefs = json.loads((HERE / "briefs.json").read_text())["briefs"]
    OUT.mkdir(parents=True, exist_ok=True)
    for k in [int(x) for x in o.samples.split(",")]:
        for b in briefs:
            order = CONDS[:]; random.Random(f"{b['id']}-{k}").shuffle(order)
            for rep, perm in ((1, order), (2, order[1:] + order[:1])):
                labels = dict(zip("XYZ", perm))
                text = {L: (folder(c, k) / f"{b['id']}-{c}.md").read_text() for L, c in labels.items()}
                prompt = PROMPT.format(brief=b["text"], **text)
                name = f"{b['id']}-s{k}-r{rep}"
                if o.dry_run:
                    log = {"result": '{"scores": {"X": 5, "Y": 6, "Z": 7}, "best": "Z", "reason": "stub"}', "dry_run": True}
                else:
                    cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                           "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
                    with tempfile.TemporaryDirectory(prefix="cj-") as ws:
                        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
                    try: log = json.loads(r.stdout)
                    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1000:]}
                m = re.search(r"\{.*\}", log.get("result", ""), re.S)
                verdict = json.loads(m.group(0)) if m else None
                rec = {"brief": b["id"], "sample": k, "rep": rep, "labels": labels, "verdict": verdict,
                       "cost": log.get("total_cost_usd"), "dry_run": o.dry_run}
                (OUT / f"{name}{'-dry' if o.dry_run else ''}.json").write_text(json.dumps(rec, indent=1))
                print(name, labels, verdict and verdict.get("best"), log.get("total_cost_usd"))

def summary():
    recs = [json.loads(f.read_text()) for f in sorted(OUT.glob("*.json")) if not f.stem.endswith("-dry")]
    scores = {c: [] for c in CONDS}; best = {c: 0 for c in CONDS}; bad = 0
    for r in recs:
        v = r["verdict"]
        if not v: bad += 1; continue
        for L, c in r["labels"].items(): scores[c].append(v["scores"][L])
        best[r["labels"][v["best"]]] += 1
    for c in CONDS:
        print(f"{c}: mean score {statistics.mean(scores[c]):.2f} (n={len(scores[c])}), picked best {best[c]}/{len(recs) - bad}")
    print(f"unparsed verdicts: {bad}; judge cost ${sum(r['cost'] or 0 for r in recs):.2f}")

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--samples", default="1,2"); a.add_argument("--model", default="claude-opus-5-5")
    a.add_argument("--budget", type=float, default=0.5); a.add_argument("--dry-run", action="store_true"); a.add_argument("--summary", action="store_true")
    o = a.parse_args()
    summary() if o.summary else run(o)
