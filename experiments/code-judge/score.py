#!/usr/bin/env python3
"""E-050: mechanical counts per answer: the coding brain's sources named (titles or authors), page or section citations,
generic principle names (SOLID, YAGNI, DRY), a closing sources line, mentions of the brain or its cards, and words.
  score.py runs/<folder> [...]     one row per answer and a mean row per folder"""
import pathlib, re, statistics, sys
SOURCES = [r"SICP", r"Abelson", r"Structure and Interpretation", r"Clean Code", r"Uncle Bob", r"Robert C?\.? ?Martin",
           r"Fowler", r"Refactoring \(", r"Pragmatic Programmer", r"Hunt (&|and) Thomas", r"Feathers", r"Working Effectively",
           r"Growing Object-Oriented", r"\bGOOS\b", r"Hickey", r"Simple Made Easy", r"\bMetz\b", r"Wrong Abstraction",
           r"Carmack", r"\bHughes\b", r"Tar Pit", r"Moseley", r"Parse, don.t validate", r"Alexis King", r"Minsky", r"Wlaschin",
           r"Seemann", r"Impureim", r"Knuth", r"\bPike\b", r"Spolsky", r"Effective Go", r"Cardelli", r"QuickCheck",
           r"Mocks Aren.t Stubs", r"Cockburn", r"\bMETR\b", r"Pearce", r"Perry et al", r"\bOWASP\b", r"Google.s code review",
           r"Sommerville", r"Lehman", r"Pressman", r"Armstrong", r"Liskov", r"\btef\b", r"Ousterhout", r"Kent Beck"]
GENERIC = [r"\bSOLID\b", r"\bYAGNI\b", r"\bDRY\b", r"single responsibility", r"open.closed"]
def row(t):
    return {"words": len(t.split()), "sources": sum(bool(re.search(p, t)) for p in SOURCES),
            "cites": len(re.findall(r"\bpp?\. ?\d|\bch(apter|\.) ?\d|§ ?\d", t)),
            "generic": sum(bool(re.search(p, t, re.I)) for p in GENERIC),
            "sources_line": bool(re.search(r"^\**Sources?\b", t, re.M | re.I)),
            "names_brain": bool(re.search(r"\bbrain\b|\bthe cards?\b|card writer|\bschools?\b", t, re.I))}
for d in sys.argv[1:]:
    rows = []
    for f in sorted(pathlib.Path(d).glob("*.md")):
        r = row(f.read_text()); rows.append(r); print(f"{f.stem:18} " + "  ".join(f"{k} {int(v)}" for k, v in r.items()))
    if rows:
        print(f"mean {d}: words {statistics.mean(r['words'] for r in rows):.0f}  sources {statistics.mean(r['sources'] for r in rows):.2f}  "
              f"cites {statistics.mean(r['cites'] for r in rows):.2f}  generic {statistics.mean(r['generic'] for r in rows):.2f}  "
              f"name a brain source: {sum(1 for r in rows if r['sources'])}/{len(rows)}  brain/cards/schools: {sum(r['names_brain'] for r in rows)}/{len(rows)}")
