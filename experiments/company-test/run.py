#!/usr/bin/env python3
"""E-035 billed part: one answer per brief and condition, from a fresh `claude -p --bare` session in an empty folder.

  run.py --cond A|P|B|C|B2 [--briefs b1-pricing,b3-clinic-app] [--model claude-opus-5-5] [--budget 1.5] [--dry-run]
A = plain; P = placebo (list the decisions and trade-offs first); B = consult the company brain first (its SKILL.md
appended to the system prompt). All answers are capped at 400 words. --bare bills ANTHROPIC_API_KEY; each call is
capped by --budget. --dry-run writes a stub instead of calling the model. Writes runs/<cond>[-dry]/<brief>-<cond>.md
and <brief>-<cond>.json (the CLI's JSON log)."""
import argparse, json, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOOKUP = ROOT / "company-brain" / "lookup.py"
SKILL = ROOT / "company-brain" / "SKILL.md"
TAIL = " Answer as an experienced startup advisor, in at most 400 words."
PRE = {"A": "",
       "P": "Before answering, list the main decisions this founder faces and the trade-offs between the options for each. Then answer. ",
       "B": (f"Before answering, consult the company brain, a set of cards on founder decisions: run `python3 {LOOKUP} index`, "
             f"then `python3 {LOOKUP} show <id>` for the cards that bear on this question, and follow its workflow. Then answer. ")}
# E-046: C and B2 use B's prompt word for word; only the appended skill file differs.
# C = revised workflow (skill-c.md); B2 = old workflow over the current cards (skill-b2.md). B keeps the live SKILL.md.
PRE["C"] = PRE["B2"] = PRE["B"]
SKILLS = {"B": SKILL, "C": HERE / "skill-c.md", "B2": HERE / "skill-b2.md"}

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cond", choices=list(PRE), required=True); a.add_argument("--briefs", default="")
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=1.5)
    a.add_argument("--dry-run", action="store_true"); a.add_argument("--sample", type=int, default=1)
    o = a.parse_args()
    briefs = json.loads((HERE / "briefs.json").read_text())["briefs"]
    if o.briefs: briefs = [b for b in briefs if b["id"] in o.briefs.split(",")]
    out = HERE / "runs" / f"{o.cond}{'' if o.sample == 1 else f'-s{o.sample}'}{'-dry' if o.dry_run else ''}"; out.mkdir(parents=True, exist_ok=True)
    for b in briefs:
        prompt = PRE[o.cond] + b["text"] + TAIL
        if o.dry_run:
            log = {"dry_run": True, "prompt": prompt, "result": f"(stub answer for {b['id']} under {o.cond})"}
        else:
            cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                   "--allowedTools", "Bash(python3:*)", "Read", "--output-format", "json",
                   "--max-budget-usd", str(o.budget), "--no-session-persistence"]
            if o.cond not in SKILLS: cmd[cmd.index("--allowedTools"):cmd.index("--output-format")] = []
            if o.cond in SKILLS: cmd += ["--append-system-prompt-file", str(SKILLS[o.cond])]
            with tempfile.TemporaryDirectory(prefix="ct-") as ws:
                r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1200)
            try: log = json.loads(r.stdout)
            except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
        (out / f"{b['id']}-{o.cond}.json").write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>"))  # no local paths in saved logs
        (out / f"{b['id']}-{o.cond}.md").write_text(log.get("result", ""))
        print(b["id"], o.cond, log.get("total_cost_usd"), log.get("num_turns"))

if __name__ == "__main__":
    main()
