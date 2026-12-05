#!/usr/bin/env python3
"""E-063 step 2: map each recall file's result line (researcher tickets) to its claims by the rules in design.md.
Writes outcomes.tsv (file, id, outcome) and mapping.tsv (file, status, reason, line)."""
import csv, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
claims = list(csv.DictReader(open(HERE / "claims.tsv"), delimiter="\t"))
byfile = {}
for c in claims: byfile.setdefault(c["file"], []).append(c["id"])
lines = [l for l in (ROOT / "agents/researcher/tickets.md").read_text().splitlines() if "memory" in l and ".md" in l]
NEG = r"(partly|wrong|unchecked|not checkable|not counted|not checked)"
out, mapping = [], []
for f, ids in byfile.items():
    cand = [l for l in lines if f"experiments/{f}" in l]
    if not cand: mapping.append((f, "excluded", "no result line", "")); continue
    line = cand[-1]; low = line.lower(); total = len(ids)
    m = re.search(r"(\d+) of (\d+) (?:fully )?(?:supported|found)", low)
    if m and m.group(1) == m.group(2) and int(m.group(1)) == total and not re.search(NEG, low):
        out += [(f, i, "supported") for i in ids]; mapping.append((f, "all", "N of N, no qualifier", line)); continue
    named = {}
    # "N partly (ID: ...; ID: ...)" -> the IDs inside the parenthesis take that outcome (design.md rule, implemented faithfully)
    for m2 in re.finditer(r"\d+ (partly|wrong(?: in detail)?|unchecked|not checkable|not counted|not checked) \(([^)]*)\)", line):
        k = m2.group(1).split()[0]
        for i in ids:
            if re.search(r"\b" + re.escape(i) + r"\b", m2.group(2)): named[i] = "unchecked" if k in ("unchecked", "not") else k
    for clause in re.split(r"[;,(]", re.sub(r"\d+ (?:partly|wrong(?: in detail)?|unchecked|not checkable|not counted|not checked) \([^)]*\)", " ", line)):
        cl = clause.lower(); kw = re.search(r"(partly|wrong|unchecked|not checkable|not counted|not checked|found|supported)", cl)
        for i in ids:
            if re.search(r"\b" + re.escape(i) + r"\b", clause) and kw:
                k = kw.group(1); named[i] = "supported" if k in ("found", "supported") else ("unchecked" if k in ("unchecked", "not checkable", "not counted", "not checked") else k)
    if not named: mapping.append((f, "excluded", "no claim IDs named and not N of N", line)); continue
    if len(named) == total:
        out += [(f, i, named[i]) for i in ids]; mapping.append((f, "named", "every claim named", line)); continue
    sc = re.search(r"(\d+)(?: of \d+)? (?:checked claims )?(?:fully )?(?:supported|found)", low)
    neg = sum(1 for v in named.values() if v != "supported"); pos = sum(1 for v in named.values() if v == "supported")
    if sc and int(sc.group(1)) + neg == total and pos <= int(sc.group(1)):
        out += [(f, i, named.get(i, "supported")) for i in ids]; mapping.append((f, "named+counts", "named failures, counts add up", line))
    else:
        mapping.append((f, "excluded", "named some, counts do not add up", line))
(HERE / "outcomes.tsv").write_text("file\tid\toutcome\n" + "\n".join("\t".join(r) for r in out) + "\n")
(HERE / "mapping.tsv").write_text("file\tstatus\treason\tline\n" + "\n".join("\t".join(r) for r in mapping) + "\n")
from collections import Counter
print(Counter(m[1] for m in mapping), "| claims mapped", len(out), "of", len(claims), "| outcomes", Counter(o[2] for o in out))
