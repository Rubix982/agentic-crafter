#!/usr/bin/env python3
"""E-051 (T-027): blind judging of (A, P, C) per public question, with each brain's earlier judge prompt imported
unchanged (company-test, sd-judge, code-judge judge.py), by two judges. Seeded order as before; two orders per question.

  judge.py --domain company|system|code --model claude-opus-5-5|claude-sonnet-5-5 [--budget 0.3] [--dry-run]
  judge.py --summary            all domains and judges
Verdicts: runs/<domain>/judge-<model>/<id>-r<k>.json."""
import argparse, importlib.util, json, pathlib, random, re, statistics, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = {"company": "company-test", "system": "sd-judge", "code": "code-judge"}
CONDS = ["A", "P", "C"]
JUDGES = ["claude-opus-5-5", "claude-sonnet-5-5"]

def prompt_for(domain):
    spec = importlib.util.spec_from_file_location(f"{domain}_judge", ROOT / "experiments" / EXP[domain] / "judge.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.PROMPT

def run(o):
    CONDS = ["A", "P", o.third]  # E-069: --third S puts S in C's seeded slot
    P = prompt_for(o.domain)
    qs = json.loads((HERE / "sources" / f"selected-{o.domain}.json").read_text())
    out = HERE / "runs" / o.domain / (f"judge-{o.model}" if o.third == "C" else f"judge-{o.model}-{o.third}"); out.mkdir(parents=True, exist_ok=True)
    for q in qs:
        order = CONDS[:]; random.Random(f"{q['id']}-1").shuffle(order)
        for rep, perm in ((1, order), (2, order[1:] + order[:1])):
            labels = dict(zip("XYZ", perm))
            text = {L: (HERE / "runs" / o.domain / c / f"{q['id']}-{c}.md").read_text() for L, c in labels.items()}
            prompt = P.format(brief=f"{q['title']}\n\n{q['text']}", **text)
            if o.dry_run:
                log = {"result": '{"scores": {"X": 5, "Y": 6, "Z": 7}, "best": "Z", "reason": "stub"}'}
            else:
                cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                       "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
                with tempfile.TemporaryDirectory(prefix="pbj-") as ws:
                    r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
                try: log = json.loads(r.stdout)
                except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1000:]}
            m = re.search(r"\{.*\}", log.get("result", ""), re.S)
            try: verdict = json.loads(m.group(0)) if m else None
            except json.JSONDecodeError: verdict = None
            rec = {"id": q["id"], "rep": rep, "labels": labels, "verdict": verdict, "cost": log.get("total_cost_usd"), "dry_run": o.dry_run}
            (out / f"{q['id']}-r{rep}{'-dry' if o.dry_run else ''}.json").write_text(json.dumps(rec, indent=1))
            print(o.domain, o.model, q["id"], rep, verdict and labels.get(verdict.get("best")), log.get("total_cost_usd"), flush=True)

def summary():
    for d in EXP:
        best = {}
        for j in JUDGES:
            recs = [json.loads(f.read_text()) for f in sorted((HERE / "runs" / d / f"judge-{j}").glob("*.json")) if not f.stem.endswith("-dry")]
            recs = [r for r in recs if r["verdict"]]
            if not recs: continue
            s = {c: [r["verdict"]["scores"][L] for r in recs for L, c2 in r["labels"].items() if c2 == c] for c in CONDS}
            diff = [r["verdict"]["scores"][{c2: L for L, c2 in r["labels"].items()}["C"]] - r["verdict"]["scores"][{c2: L for L, c2 in r["labels"].items()}["A"]] for r in recs]
            picks = {c: sum(r["labels"][r["verdict"]["best"]] == c for r in recs) for c in CONDS}
            best[j] = {(r["id"], r["rep"]): r["labels"][r["verdict"]["best"]] for r in recs}
            print(f"{d:8} {j:18} n={len(recs):2}  " + "  ".join(f"{c} {statistics.mean(s[c]):.2f}" for c in CONDS)
                  + f"  C-A {statistics.mean(diff):+.2f}  best A/P/C {picks['A']}/{picks['P']}/{picks['C']}  cost ${sum(r['cost'] or 0 for r in recs):.2f}")
        if len(best) == 2:
            k = set(best[JUDGES[0]]) & set(best[JUDGES[1]])
            print(f"{d:8} judges agree on best in {sum(best[JUDGES[0]][x] == best[JUDGES[1]][x] for x in k)} of {len(k)}")

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--domain", choices=list(EXP)); a.add_argument("--model", default="claude-opus-5-5")
    a.add_argument("--budget", type=float, default=0.3); a.add_argument("--dry-run", action="store_true"); a.add_argument("--summary", action="store_true")
    a.add_argument("--third", default="C", choices=["C", "S"])
    o = a.parse_args()
    summary() if o.summary else run(o)
