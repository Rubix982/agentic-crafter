#!/usr/bin/env python3
"""E-063 step 1: every recall claim, tagged mechanically (design.md); no outcomes. Writes claims.tsv."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
ID = re.compile(r"^(?:- )?([A-Z]{1,4}\d+[a-z]?)\s+(\S.*)$")
ATTR = re.compile(r"\b[A-Z][a-zA-Z.\-]+(?:'s|’s)\b|\b(says|argues|coined|credits?|according to|attributed|wrote|calls)\b")
rows = []
for f in sorted(ROOT.glob("*-recall/memory*.md")):
    if f.parent.name == "coding-recall": continue
    for line in f.read_text().splitlines():
        m = ID.match(line.strip())
        if not m: continue
        cid, text = m.groups()
        tags = [t for t, ok in (("figure", re.search(r"\d", text)), ("term", re.search(r"[\"“][^\"”]{2,}[\"”]", text)), ("attribution", ATTR.search(text))) if ok]
        rows.append((f.relative_to(ROOT).as_posix(), cid, ",".join(tags) or "rule", text.replace("\t", " ")))
pathlib.Path(__file__).with_name("claims.tsv").write_text("file\tid\ttags\ttext\n" + "\n".join("\t".join(r) for r in rows) + "\n")
from collections import Counter
print(len(rows), "claims in", len({r[0] for r in rows}), "files;", Counter(r[2] for r in rows).most_common(8))
