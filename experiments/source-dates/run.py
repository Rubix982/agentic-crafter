#!/usr/bin/env python3
"""E-077 (T-021): E-036's 24 blind judgments of (A, P, B) rerun with the same prompt, answers and label orders, plus one
block listing the published sources and dates of the recent cases the answers mention (sources_block.txt), inserted
before the answers. One call at a time; stops before a call once the total passes $3.
  run.py            run       run.py --score   doubt counts and B - A, before (E-036) and after"""
import importlib.util, json, pathlib, re, statistics, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; CT = ROOT / "experiments/company-test"
spec = importlib.util.spec_from_file_location("ct_judge", CT / "judge.py"); J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
BLOCK = (HERE / "sources_block.txt").read_text().strip()
PROMPT = J.PROMPT.replace("\nANSWER X:", f"\nSOURCES FOR DATED CASES IN THE ANSWERS:\n{BLOCK}\n\nANSWER X:", 1)
assert PROMPT != J.PROMPT
OUT = HERE / "runs"
DOUBT = re.compile(r"doubt|unverif|invent|fabricat|cannot (be )?verif|can.t verify|could not verify|dubious|made[- ]up|hallucin|questionable|not real|speculative|unsupported", re.I)

def run():
    OUT.mkdir(exist_ok=True)
    briefs = {b["id"]: b for b in json.loads((CT / "briefs.json").read_text())["briefs"]}
    spent = lambda: sum(json.loads(f.read_text()).get("cost") or 0 for f in OUT.glob("*.json"))
    for old in sorted((CT / "runs/judge").glob("*.json")):
        if old.stem.endswith("-dry"): continue
        rec = json.loads(old.read_text()); f = OUT / old.name
        if f.exists(): continue
        if spent() > 3.0: sys.exit("stop: total passed $3")
        k = rec["sample"]; labels = rec["labels"]
        text = {L: (J.folder(c, k) / f"{rec['brief']}-{c}.md").read_text() for L, c in labels.items()}
        prompt = PROMPT.format(brief=briefs[rec["brief"]]["text"], **text)
        cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", "claude-opus-5-5", "--tools", "",
               "--output-format", "json", "--max-budget-usd", "0.5", "--no-session-persistence"]
        with tempfile.TemporaryDirectory(prefix="sd-") as ws:
            r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
        try: log = json.loads(r.stdout)
        except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1000:]}
        m = re.search(r"\{.*\}", log.get("result", ""), re.S)
        try: v = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError: v = None
        f.write_text(json.dumps({"brief": rec["brief"], "sample": k, "rep": rec["rep"], "labels": labels, "verdict": v,
                                 "cost": log.get("total_cost_usd"), "raw": log.get("result", "")[:2000]}, indent=1))
        print(old.name, v and labels.get(v.get("best")), log.get("total_cost_usd"), flush=True)

def score():
    for name, folder in (("before (E-036)", CT / "runs/judge"), ("after (+ sources)", OUT)):
        recs = [json.loads(f.read_text()) for f in sorted(folder.glob("*.json")) if not f.stem.endswith("-dry")]
        ok = [r for r in recs if r.get("verdict")]
        if not ok: print(f"{name:18} no verdicts yet"); continue
        doubt = [r for r in ok if DOUBT.search(r["verdict"].get("reason", ""))]
        diff = [r["verdict"]["scores"][{c: L for L, c in r["labels"].items()}["B"]] - r["verdict"]["scores"][{c: L for L, c in r["labels"].items()}["A"]] for r in ok]
        best = sum(r["labels"][r["verdict"]["best"]] == "B" for r in ok)
        print(f"{name:18} n={len(ok)} unparsed={len(recs) - len(ok)} doubting reasons={len(doubt)} B-A={statistics.mean(diff):+.2f} B best={best}")
        for r in doubt: print("   ", r["brief"], r["sample"], r["rep"], "|", r["verdict"]["reason"][:300])

if __name__ == "__main__":
    score() if "--score" in sys.argv else run()
