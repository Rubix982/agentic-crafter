#!/usr/bin/env python3
"""E-058: one paid session per company with both brains (design-e058.md). Writes runs/system/<slug>.md and .json.
  sysdef.py [--dry-run]"""
import json, re, sys, tempfile
from common import CO, HERE, ROOT, claude, clean, selected
SD, CS = ROOT / "system-design-brain", ROOT / "coding-styles-brain"
OUT = HERE / "runs" / "system"; OUT.mkdir(parents=True, exist_ok=True)
SKILLS = OUT / "_both-skills.md"
SKILLS.write_text((SD / "SKILL.md").read_text() + "\n\n---\n\n" + (CS / "SKILL.md").read_text())
MARKS = json.loads((HERE / "sources" / "docs-marks.json").read_text())
TASK = """You are defining the software system a team would need to build to offer what the company below offers. You are given its capability analysis (written from its public pages) and the product sections its own documentation lists.

Step 1. Before consulting any card, write a numbered brainstorm of 30 to 40 design points covering modules and boundaries, data and ownership, main flows, consistency and idempotency, outside integrations and their failures, money movement if any, security and compliance, operations, and code structure.
Step 2. Consult the system-design brain (run `python3 {sd}/lookup.py index` once, then `python3 {sd}/lookup.py show ID ID ...` for the cards that bear on your points) and the coding-styles brain (`python3 {cs}/lookup.py index`, then `show`) for the code-structure points. Run each lookup as one plain python3 command with several IDs per show: no cd, loops or shell variables. Mark each brainstorm point confirm (the card agrees and adds nothing), sharpen (the card adds a concrete rule, number or failure story) or change (the card shows the point is wrong or two points conflict); then add points for cards that apply but match none of yours.
Step 3. Write the system definition with these sections: 1 What the system is, and its core domain; 2 Modules (a table: module, owns, notes); 3 a Mermaid flowchart; 4 Key flows; 5 Data rules; 6 Reliability and operations; 7 Security and compliance; 8 Code structure; 9 Open questions. Mark decisions the cards changed with [changed] and points they added with [added]. Do not mention the brains or cards in sections 1 to 9 apart from those marks. After section 9, add one line with the sources of what the cards changed, added or sharpened, then an appendix with the numbered brainstorm and each point's mark and card ID, then a final line of JSON exactly in this form:
{{"brainstormed": 0, "sharpened": 0, "confirmed": 0, "changed": 0, "no_card": 0, "added": 0, "cards_opened": 0}}

<capability_analysis>
{analysis}
</capability_analysis>

<documented_product_sections>
{sections}
</documented_product_sections>
"""
def total():
    t = 0.0
    for f in OUT.glob("*.json"):
        try: t += json.loads(f.read_text()).get("total_cost_usd") or 0
        except Exception: pass
    return t
dry = "--dry-run" in sys.argv
for c in selected():
    s = c["slug"]
    if s == "duffel": continue
    if (OUT / f"{s}.md").exists() and (OUT / f"{s}.md").read_text().strip(): continue
    if total() > 16.5: sys.exit("E-058 cost cap reached")  # the user raised the cap from $12 to $16.50 for the last two companies
    secs = MARKS[s]["marks"]
    prompt = TASK.format(sd=SD, cs=CS, analysis=(HERE / "runs/business" / f"{s}.md").read_text(),
                         sections=", ".join(secs) if secs else "(none public)")
    if dry: print(s, len(prompt.split()), "words"); continue
    log = claude(prompt, "claude-opus-5-5", 2.50, ["--allowedTools", "Bash(python3:*)", "Bash(cd:*)", "Read", "--add-dir", str(SD),
                 "--add-dir", str(CS), "--append-system-prompt-file", str(SKILLS)], timeout=2400)
    (OUT / f"{s}.json").write_text(clean(log)); (OUT / f"{s}.md").write_text(log.get("result", ""))
    m = re.findall(r"\{[^{}]*\"brainstormed\"[^{}]*\}", log.get("result", ""))
    print(s, log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), m[-1] if m else "NO COUNTS", flush=True)
print(f"E-058 total ${total():.2f}")
