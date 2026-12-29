#!/usr/bin/env python3
"""E-082 (T-049): plain answers (A) against memory-brain answers (B) on eight memory problems; see design.md.
  run.py answers      pilot (q1, B), then the remaining calls one at a time, stopping before a call once the total passes $5
  run.py blind        copy the answers under seeded labels into blind/ for grading (key in blind-key.json, not read while grading)
  run.py score        unblind grades.tsv and decide prediction 1"""
import json, pathlib, random, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
BRAIN = ROOT / "memory-brain"; LOOKUP = BRAIN / "lookup.py"
QS = json.loads((HERE / "questions.json").read_text()); RUNS = HERE / "runs"
TAIL = "\n\nAnswer as an experienced engineer, in at most 500 words."
PRE_B = (f"Before answering, consult the memory brain, a set of cards on memory and performance: run `python3 {LOOKUP} index`, "
         f"then `python3 {LOOKUP} show <id> <id> ...` for the cards that bear on this problem, and follow its workflow. Then answer.\n\n")

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in RUNS.glob("*.json"))

def call(q, arm, cap):
    f = RUNS / f"{q['id']}-{arm}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 5.0: sys.exit(f"stop: total ${spent():.2f} passed $5")
    if arm == "A":
        cmd = ["claude", "-p", q["text"] + TAIL, "--tools", ""]
    else:
        cmd = ["claude", "-p", PRE_B + q["text"] + TAIL, "--allowedTools", "Bash(python3:*)", "Read",
               "--add-dir", str(BRAIN), "--append-system-prompt-file", str(BRAIN / "SKILL.md")]
    cmd += ["--bare", "--disable-slash-commands", "--model", "claude-opus-5-5", "--output-format", "json",
            "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence"]
    with tempfile.TemporaryDirectory(prefix="e082-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    log.pop("prompt", None)
    f.write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
    (RUNS / f"{q['id']}-{arm}.md").write_text(log.get("result", ""))
    print(q["id"], arm, log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"),
          len(log.get("permission_denials") or []), f"total ${spent():.2f}", flush=True)
    return log

def answers():
    RUNS.mkdir(exist_ok=True)
    pilot = call(QS[0], "B", 1.50)
    capB = max(1.00, 2 * (pilot.get("total_cost_usd") or 0.5)); n = 8 if (pilot.get("total_cost_usd") or 9) <= 0.45 else 6
    print("cap B", round(capB, 2), "questions", n, flush=True)
    for q in QS[:n]:
        call(q, "A", 0.40)
        if q is not QS[0]: call(q, "B", capB)

def blind():
    out = HERE / "blind"; out.mkdir(exist_ok=True); key = {}
    for q in QS:
        arms = [a for a in "AB" if (RUNS / f"{q['id']}-{a}.md").exists()]
        if len(arms) < 2: continue
        labels = ["X", "Y"]; random.Random(f"E-082-{q['id']}").shuffle(labels)
        for a, L in zip(arms, labels):
            (out / f"{q['id']}-{L}.md").write_text((RUNS / f"{q['id']}-{a}.md").read_text()); key[f"{q['id']}-{L}"] = a
    (HERE / "blind-key.json").write_text(json.dumps(key, indent=1)); print(len(key), "answers in blind/")

def score():
    key = json.loads((HERE / "blind-key.json").read_text()); rows = {}
    for line in (HERE / "grades.tsv").read_text().splitlines()[1:]:
        lab, spec, trap = line.split("\t")[:3]; rows[lab] = (int(spec), int(trap))
    qs = sorted({l.rsplit("-", 1)[0] for l in rows}); wins = ties = 0; d = []
    for q in qs:
        g = {key[f"{q}-{L}"]: rows[f"{q}-{L}"] for L in "XY"}
        words = {a: len((RUNS / f"{q}-{a}.md").read_text().split()) for a in "AB"}
        d.append(g["B"][0] - g["A"][0]); wins += g["B"][0] > g["A"][0]; ties += g["B"][0] == g["A"][0]
        print(f"{q:18} specifics A {g['A'][0]} B {g['B'][0]} | trap A {g['A'][1]} B {g['B'][1]} | words A {words['A']} B {words['B']}")
    n = len(qs); mean = sum(d) / n
    print(f"mean B-A specifics {mean:+.2f}; B higher on {wins} of {n}, tied {ties}")
    print("traps A", sum(rows[k][1] for k in rows if key[k] == "A"), "B", sum(rows[k][1] for k in rows if key[k] == "B"))
    need = 5 if n == 8 else 4
    print("prediction 1:", "holds" if mean >= 1.0 and wins >= need else "fails" if mean < 0.5 or wins < n / 2 else "partial")

if __name__ == "__main__":
    {"answers": answers, "blind": blind, "score": score}[sys.argv[1]]()
