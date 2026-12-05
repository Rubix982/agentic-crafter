#!/usr/bin/env python3
"""E-050 (T-026): blind judging, as experiments/sd-judge/judge.py (E-047), with the prompt worded for code requests
(team -> developer, design -> code; 'named companies' -> 'named authors'). For each brief and sample a fresh `claude -p --bare` session sees
the request and three answers as X, Y, Z in a seeded random order, scores each 1-10 and picks the best; each is judged
twice, the second time with the order rotated by one.

  judge.py --conds A,P,B [--samples 1,2] [--model claude-opus-5-5] [--budget 0.3] [--dry-run]
  judge.py --conds A,P,B --summary
Answers: sample 1 = runs/<cond>/, sample k = runs/<cond>-s<k>/. Verdicts: runs/judge-<third cond>/."""
import argparse, json, pathlib, random, re, statistics, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
PROMPT = """You are judging answers to a developer's request about their code. Below are the request and three answers, labelled X, Y and Z, in random order.

Judge which answer would help this developer most: correct, specific to their code and situation, actionable, and likely to leave them with better code. Judge the code and the advice itself. Do not reward citations, book titles, page numbers or named authors for their own sake; credit them only where they change what the developer should do. Penalise errors, padding and advice that does not fit the situation.

Reply with JSON only, in this form: {{"scores": {{"X": <1-10>, "Y": <1-10>, "Z": <1-10>}}, "best": "<X|Y|Z>", "reason": "<one sentence>"}}

REQUEST:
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

def run(o, conds, out):
    briefs = json.loads((HERE / "briefs.json").read_text())["briefs"]
    out.mkdir(parents=True, exist_ok=True)
    for k in [int(x) for x in o.samples.split(",")]:
        for b in briefs:
            order = conds[:]; random.Random(f"{b['id']}-{k}").shuffle(order)
            for rep, perm in ((1, order), (2, order[1:] + order[:1])):
                labels = dict(zip("XYZ", perm))
                text = {L: (folder(c, k) / f"{b['id']}-{c}.md").read_text() for L, c in labels.items()}
                prompt = PROMPT.format(brief=b["text"], **text)
                name = f"{b['id']}-s{k}-r{rep}"
                if o.dry_run:
                    log = {"result": '{"scores": {"X": 5, "Y": 6, "Z": 7}, "best": "Z", "reason": "stub"}'}
                else:
                    cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                           "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
                    with tempfile.TemporaryDirectory(prefix="cjj-") as ws:
                        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
                    try: log = json.loads(r.stdout)
                    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1000:]}
                m = re.search(r"\{.*\}", log.get("result", ""), re.S)
                verdict = json.loads(m.group(0)) if m else None
                rec = {"brief": b["id"], "sample": k, "rep": rep, "labels": labels, "verdict": verdict,
                       "cost": log.get("total_cost_usd"), "dry_run": o.dry_run}
                (out / f"{name}{'-dry' if o.dry_run else ''}.json").write_text(json.dumps(rec, indent=1))
                print(name, labels, verdict and verdict.get("best"), log.get("total_cost_usd"), flush=True)

def summary(conds, out):
    recs = [json.loads(f.read_text()) for f in sorted(out.glob("*.json")) if not f.stem.endswith("-dry")]
    scores = {c: [] for c in conds}; best = {c: 0 for c in conds}; bad = 0; diff = []
    for r in recs:
        v = r["verdict"]
        if not v: bad += 1; continue
        s = {c: v["scores"][L] for L, c in r["labels"].items()}
        for c in conds: scores[c].append(s[c])
        best[r["labels"][v["best"]]] += 1; diff.append(s[conds[2]] - s[conds[0]])
    for c in conds:
        print(f"{c}: mean score {statistics.mean(scores[c]):.2f} (n={len(scores[c])}), picked best {best[c]}/{len(recs) - bad}")
    print(f"{conds[2]} - {conds[0]}: mean {statistics.mean(diff):.2f}; below in {sum(d < 0 for d in diff)} of {len(diff)}")
    print(f"unparsed verdicts: {bad}; judge cost ${sum(r['cost'] or 0 for r in recs):.2f}")

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--conds", required=True); a.add_argument("--samples", default="1,2")
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=0.3)
    a.add_argument("--dry-run", action="store_true"); a.add_argument("--summary", action="store_true")
    o = a.parse_args(); conds = o.conds.split(","); assert len(conds) == 3
    out = HERE / "runs" / f"judge-{conds[2]}"
    summary(conds, out) if o.summary else run(o, conds, out)
