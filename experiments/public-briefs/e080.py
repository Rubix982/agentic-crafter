#!/usr/bin/env python3
"""E-080 (T-043): the coding brain with a step asking for a check the reader can do themselves (skill-v.md: the coding
SKILL.md as E-051 ran it, 28afb6f, plus step 7), on E-051's eight Code Review questions; then Sonnet 5.5 judges (A, P, V)
in E-051's seeded orders, V in C's slot, two orders each (16 judgments).
A pilot (the first question) sets the answer cap to max($1.00, 2 x its cost). One call at a time; stops before a call
once the total passes $5.
  e080.py answers | e080.py judge | e080.py --score"""
import importlib.util, json, pathlib, random, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
def mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
RUN = mod("pb_run", HERE / "run.py"); JUDGE = mod("pb_judge", HERE / "judge.py")
CODE = mod("cj_run", ROOT / "experiments/code-judge/run.py")
QS = json.loads((HERE / "sources/selected-code.json").read_text())
ANS = HERE / "runs/code/V"; JDG = HERE / "runs/code/judge-claude-sonnet-5-5-V"
BRAIN = ROOT / "coding-styles-brain"

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in ANS.glob("*.json")) + \
           sum(json.loads(f.read_text()).get("cost") or 0 for f in JDG.glob("*.json"))

def answer(q, cap):
    f = ANS / f"{q['id']}-V.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 5.0: sys.exit("stop: total passed $5")
    cmd = ["claude", "-p", CODE.PRE["B"] + RUN.question(q) + CODE.TAIL, "--bare", "--disable-slash-commands", "--model", "claude-opus-5-5",
           "--output-format", "json", "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence",
           "--allowedTools", "Bash(python3:*)", "Bash(cd:*)", "Read", "--add-dir", str(BRAIN), "--append-system-prompt-file", str(HERE / "skill-v.md")]
    with tempfile.TemporaryDirectory(prefix="pbv-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    log.pop("prompt", None)
    f.write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
    (ANS / f"{q['id']}-V.md").write_text(log.get("result", ""))
    print("answer", q["id"], log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"), len(log.get("permission_denials") or []), flush=True)
    return log

def answers():
    ANS.mkdir(parents=True, exist_ok=True)
    pilot = answer(QS[0], 1.50)
    cap = max(1.00, 2 * (pilot.get("total_cost_usd") or 0.5)); print("cap", round(cap, 2), flush=True)
    for q in QS[1:]: answer(q, cap)

def judge():
    P = JUDGE.prompt_for("code"); JDG.mkdir(parents=True, exist_ok=True)
    for q in QS:
        order = ["A", "P", "V"]; random.Random(f"{q['id']}-1").shuffle(order)
        for rep, perm in ((1, order), (2, order[1:] + order[:1])):
            f = JDG / f"{q['id']}-r{rep}.json"
            if f.exists(): continue
            if spent() > 5.0: sys.exit("stop: total passed $5")
            labels = dict(zip("XYZ", perm))
            text = {L: (HERE / "runs/code" / c / f"{q['id']}-{c}.md").read_text() for L, c in labels.items()}
            cmd = ["claude", "-p", P.format(brief=f"{q['title']}\n\n{q['text']}", **text), "--bare", "--disable-slash-commands",
                   "--model", "claude-sonnet-5-5", "--output-format", "json", "--max-budget-usd", "0.30", "--no-session-persistence"]
            with tempfile.TemporaryDirectory(prefix="pbvj-") as ws:
                r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
            try: log = json.loads(r.stdout)
            except json.JSONDecodeError: log = {"error": "no json"}
            raw = log.get("result", ""); v = None
            for m in re.finditer(r"\{[^{}]*\{[^{}]*\}[^{}]*\}", raw, re.S):  # first object with nested scores
                try: v = json.loads(m.group(0)); break
                except json.JSONDecodeError: pass
            f.write_text(json.dumps({"id": q["id"], "rep": rep, "labels": labels, "verdict": v, "cost": log.get("total_cost_usd"), "raw": raw[:2500]}, indent=1))
            print("judge", q["id"], rep, v and labels.get(v.get("best")), log.get("total_cost_usd"), flush=True)

def score():
    import statistics as st
    recs = [json.loads(f.read_text()) for f in sorted(JDG.glob("*.json"))]
    ok = [r for r in recs if r["verdict"]]
    inv = lambda r: {c: L for L, c in r["labels"].items()}
    diff = [r["verdict"]["scores"][inv(r)["V"]] - r["verdict"]["scores"][inv(r)["A"]] for r in ok]
    print(f"Sonnet, V: n={len(ok)} (unparsed {len(recs) - len(ok)}), V-A {st.mean(diff):+.2f}, best "
          f"{ {c: sum(r['labels'][r['verdict']['best']] == c for r in ok) for c in 'APV'} }, cost ${spent():.2f}")
    for r in ok: print(r["id"], r["rep"], "V=" + inv(r)["V"], r["verdict"]["scores"], "|", r["verdict"].get("reason", ""))

if __name__ == "__main__":
    {"answers": answers, "judge": judge, "--score": score}[sys.argv[1]]()
