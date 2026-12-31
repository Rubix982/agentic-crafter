#!/usr/bin/env python3
"""R-192: check every evidence quote on diagrams-brain cards in its cited saved page (whole document).
Usage: diagrams_audit.py [RECORD.tsv]      Evidence lines look like:  - "quote" [key]"""
import datetime, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[4]
CARDS = ROOT / "diagrams-brain" / "cards"
W = ROOT / "agents/researcher/findings/web-sources/diagrams"
TEXT = {"c4-introduction": "c4-introduction.txt", "c4-notation": "c4-notation.txt", "c4-checklist": "c4-checklist.txt",
        "c4-system-context": "c4-diagrams-system-context.txt", "c4-container": "c4-diagrams-container.txt",
        "c4-component": "c4-diagrams-component.txt", "c4-dynamic": "c4-diagrams-dynamic.txt", "c4-faq": "c4-diagrams-faq.txt",
        "c4-what-is-a-container": "c4-abstractions-container.txt", "gtw-illustrations": "gtw-illustrations.txt",
        "mermaid-flowchart": "mermaid-flowchart.txt"}
def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
rows, bad = [], 0
for f in sorted(CARDS.glob("*.md")):
    for block in re.split(r"\n### ", f.read_text())[1:]:
        cid = block.split("\n", 1)[0].strip()
        ev = block.split("\n- evidence:", 1)[1] if "\n- evidence:" in block else ""
        for q, key in re.findall(r'^\s*- "(.+)" \[([a-z0-9-]+)\]\s*$', ev, re.M):
            src = W / TEXT[key]
            found = src.exists() and norm(q) in norm(src.read_text(errors="replace"))
            bad += not found; rows.append((cid, key, "whole page", "in the saved page" if found else "not found"))
            if not found: print("NOT FOUND:", cid, key, q[:80])
today = datetime.date.today().isoformat()
print(f"quotes: {len(rows)}; not found: {bad}")
if len(sys.argv) > 1:
    out = [f"# Written by agents/researcher/findings/cite-audit/diagrams_audit.py on {today}: where each card's evidence quote",
           "# was found when checked against the cited source. The sources are not shipped; this record is.",
           "card\tsource\tcited\tresult\tchecked"] + ["\t".join(r + (today,)) for r in rows]
    pathlib.Path(sys.argv[1]).write_text("\n".join(out) + "\n"); print("record ->", sys.argv[1])
sys.exit(1 if bad else 0)  # E-089: a failure is an exit code, so tools/check.py can rely on it
