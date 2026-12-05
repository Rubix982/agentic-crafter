#!/usr/bin/env python3
"""E-047: mechanical counts per answer. Page citations ("p. 12", "pp. 3-5"), the brain's books named (titles or
authors), other standards named, a closing sources line, and mentions of the brain or its cards.
  score.py runs/<folder> [...]     prints one row per answer and a mean row per folder"""
import pathlib, re, statistics, sys
BOOKS = [r"Kleppmann", r"Data-Intensive", r"\bDDIA\b", r"Nygard", r"Release It", r"SRE Workbook", r"Site Reliability",
         r"Building Secure and Reliable", r"Domain-Driven", r"\bEvans\b", r"Clean Architecture", r"System Design Interview",
         r"\bXu\b", r"Accelerate", r"Forsgren", r"Mythical Man-Month", r"\bBrooks\b", r"Growing Object-Oriented",
         r"Pragmatic Programmer", r"Hunt (&|and) Thomas", r"Advanced Microservices", r"Information Retrieval",
         r"Local-First", r"Builders'? Library", r"Well-Architected", r"\bDORA\b", r"Huyen", r"Yan et al"]
OTHER = [r"OWASP", r"\bNIST\b", r"\bRFC ?\d", r"\bW3C\b", r"\bWCAG\b", r"\bPCI\b", r"\bGDPR\b", r"\bHIPAA\b"]
def row(t):
    return {"words": len(t.split()), "pages": len(re.findall(r"\bpp?\. ?\d", t)),
            "books": sum(bool(re.search(p, t)) for p in BOOKS), "other": sum(bool(re.search(p, t)) for p in OTHER),
            "sources_line": bool(re.search(r"^\**Sources?\b", t, re.M | re.I)),
            "names_brain": bool(re.search(r"\bbrain\b|\bcards?\b|card writer", t, re.I))}
for d in sys.argv[1:]:
    rows = []
    for f in sorted(pathlib.Path(d).glob("*.md")):
        r = row(f.read_text()); rows.append(r); print(f"{f.stem:18} " + "  ".join(f"{k} {int(v)}" for k, v in r.items()))
    if rows:
        cites = sum(1 for r in rows if r["pages"] or r["books"])
        print(f"mean {d}: words {statistics.mean(r['words'] for r in rows):.0f}  pages {statistics.mean(r['pages'] for r in rows):.2f}  "
              f"books {statistics.mean(r['books'] for r in rows):.2f}  other {statistics.mean(r['other'] for r in rows):.2f}  "
              f"cite a page or brain book: {cites}/{len(rows)}  name brain/cards: {sum(r['names_brain'] for r in rows)}/{len(rows)}")
