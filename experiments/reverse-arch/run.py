#!/usr/bin/env python3
"""E-054 answers: N (name and one-liner), A (pack), C (pack and the system-design brain), Opus 5.5 (design-e054.md).
Writes runs/<cond>/<slug>.md and .json.  run.py --cond N|A|C [--budget X]"""
import argparse, json, sys
from common import BRAIN, CO, HERE, claude, clean, selected, total
LOOKUP = BRAIN / "lookup.py"
REQ = ("Infer how {name}'s software system is probably built: the main services, data stores, queues, outside providers and "
       "technologies, and how data flows between them. Give (1) a Mermaid flowchart and (2) a list of components, each with the "
       "evidence for it and a confidence (high, medium or low). At most 700 words plus the diagram.")
PRE_C = (f"Before answering, consult the system-design brain, a set of cards on design decisions: run `python3 {LOOKUP} index`, "
         f"then `python3 {LOOKUP} show <id>` for the cards that bear on this system, and follow its workflow. Then answer. ")
a = argparse.ArgumentParser(); a.add_argument("--cond", choices="NAC", required=True); a.add_argument("--budget", type=float, default=0.6)
o = a.parse_args(); out = HERE / "runs" / o.cond; out.mkdir(parents=True, exist_ok=True)
for c in selected():
    if total() > 15: sys.exit("cost cap reached")
    if (out / f"{c['slug']}.md").exists() and (out / f"{c['slug']}.md").read_text().strip(): continue  # resume
    head = f"{c['name']} ({c['website']}): {c['one_liner']}\n\n"
    pages = "" if o.cond == "N" else "Public pages from the company's website:\n<pages>\n" + (CO / c["slug"] / "pack.txt").read_text() + "\n</pages>\n\n"
    prompt = (PRE_C if o.cond == "C" else "") + head + pages + REQ.format(name=c["name"])
    extra = ["--allowedTools", "Bash(python3:*)", "Bash(cd:*)", "Read", "--add-dir", str(BRAIN),
             "--append-system-prompt-file", str(BRAIN / "SKILL.md")] if o.cond == "C" else []
    log = claude(prompt, "claude-opus-5-5", o.budget, extra)
    (out / f"{c['slug']}.json").write_text(clean(log)); (out / f"{c['slug']}.md").write_text(log.get("result", ""))
    print(o.cond, c["slug"], log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), flush=True)
