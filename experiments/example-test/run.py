#!/usr/bin/env python3
"""E-084 (T-016): do the coding cards' runnable examples change the code Claude writes? See design.md.
  run.py answers   pilot (t1, E, sample 1), then every call one at a time; stop before a call once the total passes $5
  run.py score     count each answer's habit with detect.py and decide the prediction"""
import json, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; SRC = ROOT / "coding-styles-brain"
sys.path.insert(0, str(HERE)); from detect import count
TASKS = json.loads((HERE / "tasks.json").read_text()); RUNS = HERE / "runs"
TAIL = "\n\nAnswer as an experienced engineer, in at most 400 words, code included."
ARMS, SAMPLES = ("A", "B", "E"), (1, 2)

def brain_copy(dst, with_examples):
    dst.mkdir()
    for name in ("lookup.py", "verified.tsv"): shutil.copy(SRC / name, dst / name)
    shutil.copytree(SRC / "cards", dst / "cards")
    skill = (SRC / "SKILL.md").read_text()
    if with_examples: shutil.copytree(SRC / "examples", dst / "examples", ignore=shutil.ignore_patterns("__pycache__"))
    else: skill = "\n".join(l for l in skill.splitlines() if not l.startswith("- `example ID...`")) + "\n"
    (dst / "SKILL.md").write_text(skill)

def prompt(task, arm, lookup):
    if arm == "A": return task["text"] + TAIL
    pre = (f"Before answering, consult the coding-styles brain, a set of cards on coding decisions: run `python3 {lookup} index`, "
           f"then `python3 {lookup} show <id> <id> ...` for the cards that bear on this task, and follow its workflow.")
    if arm == "E": pre += f" For each card you open, also run `python3 {lookup} example <id>` and read its before-and-after example."
    return pre + " Then answer.\n\n" + task["text"] + TAIL

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in RUNS.glob("*.json"))

def call(task, arm, sample, cap):
    f = RUNS / f"{task['id']}-{arm}-s{sample}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 5.0: sys.exit(f"stop: total ${spent():.2f} passed $5")
    with tempfile.TemporaryDirectory(prefix="e084-") as ws:
        ws = pathlib.Path(ws); cmd = ["claude"]
        if arm == "A":
            cmd += ["-p", prompt(task, arm, None), "--tools", ""]
        else:
            brain = ws / "coding-brain"; brain_copy(brain, arm == "E")
            cmd += ["-p", prompt(task, arm, brain / "lookup.py"), "--allowedTools", "Bash(python3:*)", "Read",
                    "--add-dir", str(brain), "--append-system-prompt-file", str(brain / "SKILL.md")]
        cmd += ["--bare", "--disable-slash-commands", "--model", "claude-opus-5-5", "--output-format", "json",
                "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence"]
        work = ws / "work"; work.mkdir()
        r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=1500)
        try: log = json.loads(r.stdout)
        except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
        log.pop("prompt", None)
        text = json.dumps(log, indent=1).replace(str(ws), "<tmp>").replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~")
    f.write_text(text); (RUNS / f"{f.stem}.md").write_text(log.get("result", ""))
    print(f.stem, log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"), f"total ${spent():.2f}", flush=True)
    return log

def answers():
    RUNS.mkdir(exist_ok=True)
    pilot = call(TASKS[0], "E", 1, 1.50); cap = max(1.00, 2 * (pilot.get("total_cost_usd") or 0.5)); print("brain cap", round(cap, 2), flush=True)
    for s in SAMPLES:
        for t in TASKS:
            for a in ARMS: call(t, a, s, 0.40 if a == "A" else cap)

def score():
    tot = {a: 0 for a in ARMS}; rows = []
    for t in TASKS:
        line = [t["id"]]
        for a in ARMS:
            ns = []
            for s in SAMPLES:
                md = RUNS / f"{t['id']}-{a}-s{s}.md"
                n, bad = count(t["detector"], md.read_text()) if md.exists() else (None, 0)
                ns.append(n); tot[a] += n or 0
                if bad: line.append(f"({a}s{s}: {bad} block(s) unparsed)")
            line.append(f"{a} {ns}")
        rows.append(" | ".join(line))
    print("\n".join(rows)); print("totals", tot)
    B, E = tot["B"], tot["E"]
    verdict = ("no room (B under 4)" if B < 4 else "examples help" if E <= B / 2 else
               "no effect" if E >= B - 1 else "partial")
    print("prediction:", verdict)

if __name__ == "__main__":
    {"answers": answers, "score": score}[sys.argv[1]]()
