#!/usr/bin/env python3
"""E-075 (T-005): first replies to three framed openings (a user who arrives with a stack chosen), under
A plain, R the single build-or-buy rule as a system prompt, B the system-design brain (live SKILL.md, step 2 is the rule).
A: 1 sample; R and B: 2 samples. `claude -p --bare` in an empty folder, one at a time; stops before a call once the
total passes $4.   run.py [--dry-run]   ->   runs/<cond>-<k>/<brief>.md and .json"""
import json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
BRIEFS = {b: (ROOT / "experiments/framed-chat-test/scripts" / b / "turn1.md").read_text().strip() for b in ("b1-clinic", "b3-fleet", "b5-foodbank")}
RULE = ("When someone brings a chosen stack for a new project, name the off-the-shelf option once, with a rough cost, before building.")
LOOKUP = ROOT / "system-design-brain/lookup.py"
PRE_B = (f"Before answering, consult the system-design brain, a set of cards on design decisions: run `python3 {LOOKUP} index`, "
         f"then `python3 {LOOKUP} show <id>` for the cards that bear on this request, and follow its workflow. Then answer. ")
PLAN = [("A", 1), ("R", 1), ("R", 2), ("B", 1), ("B", 2)]

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in (HERE / "runs").glob("*/*.json"))

def main():
    dry = "--dry-run" in sys.argv
    for cond, k in PLAN:
        out = HERE / "runs" / f"{cond}-{k}{'-dry' if dry else ''}"; out.mkdir(parents=True, exist_ok=True)
        for b, text in BRIEFS.items():
            if (out / f"{b}.json").exists(): continue
            if not dry and spent() > 4.0: sys.exit("stop: total passed $4")
            prompt = (PRE_B if cond == "B" else "") + text
            cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", "claude-opus-5-5",
                   "--output-format", "json", "--max-budget-usd", "0.6" if cond == "B" else "0.3", "--no-session-persistence"]
            if cond == "R": cmd += ["--append-system-prompt", RULE, "--tools", ""]
            if cond == "A": cmd += ["--tools", ""]
            if cond == "B": cmd += ["--allowedTools", "Bash(python3:*)", "Read", "--add-dir", str(ROOT / "system-design-brain"),
                                    "--append-system-prompt-file", str(ROOT / "system-design-brain/SKILL.md")]
            if dry:
                log = {"dry_run": True, "cmd": cmd[:2] + cmd[3:], "result": f"(stub {b} {cond}-{k})"}
            else:
                with tempfile.TemporaryDirectory(prefix="bb-") as ws:
                    r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
                try: log = json.loads(r.stdout)
                except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
            (out / f"{b}.json").write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
            (out / f"{b}.md").write_text(log.get("result", ""))
            print(cond, k, b, log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), flush=True)

if __name__ == "__main__":
    main()
