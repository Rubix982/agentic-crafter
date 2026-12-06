#!/usr/bin/env python3
"""E-076 (T-015): four coding tasks, answered in text (no tools), plain (A) or with STYLE.md appended to the system
prompt (S), two samples each. A pilot (S, t3-charge, sample 1) runs first and sets the per-answer cap to
max($0.50, 3 x its cost). One call at a time; stops before a call once the total passes $6.
  run.py            run (pilot first)        run.py --score   apply check.py to every answer and tally"""
import importlib.util, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
TASKS = json.loads((HERE / "tasks.json").read_text())["tasks"]
TAIL = "\n\nReply with the code and at most three sentences of explanation."
RUNS = HERE / "runs"

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in RUNS.glob("*/*.json"))

def answer(cond, k, task, cap):
    out = RUNS / f"{cond}-{k}"; out.mkdir(parents=True, exist_ok=True)
    f = out / f"{task['id']}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 6.0: sys.exit("stop: total passed $6")
    cmd = ["claude", "-p", task["text"] + TAIL, "--bare", "--disable-slash-commands", "--model", "claude-opus-5-5", "--tools", "",
           "--output-format", "json", "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence"]
    if cond == "S": cmd += ["--append-system-prompt-file", str(HERE / "STYLE.md")]
    with tempfile.TemporaryDirectory(prefix="sp-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=900)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    f.write_text(json.dumps(log, indent=1).replace(str(pathlib.Path.home()), "~"))
    (out / f"{task['id']}.md").write_text(log.get("result", ""))
    print(cond, k, task["id"], log.get("total_cost_usd"), log.get("subtype"), flush=True)
    return log

def run():
    t3 = next(t for t in TASKS if t["id"] == "t3-charge")
    pilot = answer("S", 1, t3, 1.00)
    cap = max(0.50, 3 * (pilot.get("total_cost_usd") or 0.30))
    print("cap per answer:", round(cap, 2), flush=True)
    for cond in ("A", "S"):
        for k in (1, 2):
            for t in TASKS:
                answer(cond, k, t, cap)

def score():
    spec = importlib.util.spec_from_file_location("check", HERE / "check.py"); ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
    tally = {}
    for d in sorted(RUNS.iterdir()):
        cond = d.name.split("-")[0]
        for t in TASKS:
            md = (d / f"{t['id']}.md")
            if not md.exists(): continue
            for name, (ok, why) in ck.checks(md.read_text(), t["id"]).items():
                tally.setdefault(cond, {}).setdefault(f"{t['id']}:{name}", []).append(ok)
                print(d.name, t["id"], name, "pass" if ok else "FAIL", "-", why)
    for cond, rules in tally.items():
        n = sum(len(v) for v in rules.values()); p = sum(sum(v) for v in rules.values())
        print(f"{cond}: {p} of {n} checks pass")
    print(f"total cost ${spent():.2f}")

if __name__ == "__main__":
    score() if "--score" in sys.argv else run()
