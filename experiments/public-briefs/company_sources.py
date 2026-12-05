#!/usr/bin/env python3
"""E-051 prediction 2, company brain only. company-test/score.py scores against briefs.json rubric IDs, which public
questions do not have, so this check is ad hoc (as design.md says): an answer counts if it cites a page or names a
source the company brain draws on. The list was written after the answers existed; it is printed here so it can be
argued with. The system and code checks use sd-judge/score.py and code-judge/score.py unchanged.
  company_sources.py runs/company/A runs/company/P runs/company/C"""
import pathlib, re, sys
SRC = [r"Lean Startup", r"\bRies\b", r"Zero to One", r"\bThiel\b", r"Hard Thing", r"Horowitz", r"Paul Graham", r"\bPG\b",
       r"Y Combinator", r"\bYC\b", r"Sean Ellis", r"Mom Test", r"Fitzpatrick", r"Crossing the Chasm", r"Moore", r"\bMETR\b",
       r"\bDORA\b", r"Gallup", r"\bPew\b", r"Kahneman", r"Lovallo", r"Five Dysfunctions", r"Lencioni", r"Grove", r"High Output",
       r"Good to Great", r"\bCollins\b", r"Stockdale", r"Rumelt", r"Thinking in Systems", r"Meadows", r"Munger", r"Buffett",
       r"Mythical", r"Brooks", r"83\(b\)", r"\bSAFE\b", r"Do Things That Don.t Scale", r"Superhuman", r"Vohra", r"Andreessen",
       r"Christensen", r"Blank", r"Four Steps"]
for d in sys.argv[1:]:
    rows = []
    for f in sorted(pathlib.Path(d).glob("*.md")):
        t = f.read_text()
        rows.append((sum(bool(re.search(p, t)) for p in SRC), len(re.findall(r"\bpp?\. ?\d", t)),
                     bool(re.search(r"^\**Sources?\b", t, re.M | re.I)), len(t.split())))
    print(f"{d}: words {sum(r[3] for r in rows) / len(rows):.0f}  cite a page or name a source "
          f"{sum(1 for r in rows if r[0] or r[1])}/{len(rows)}  closing sources line {sum(r[2] for r in rows)}/{len(rows)}")
