#!/usr/bin/env python3
"""R-019 / T-009: is each card's evidence quote on the page `lookup.py page` opens?
Usage: audit.py TEXT_CACHE_DIR [RECORD.tsv]   (book texts are extracted there on first run;
with RECORD.tsv, also write one row per card: where its quote was found, E-028)"""
import importlib.util, pathlib, re, subprocess, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[4]
SKILL = ROOT / "system-design-brain"  # moved to the top level in E-026
spec = importlib.util.spec_from_file_location("lookup", SKILL / "lookup.py")
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
CACHE = pathlib.Path(sys.argv[1]); CACHE.mkdir(exist_ok=True)

def norm(s):  # alphanumerics only; drop letter pairs some PDFs lose as ligatures, per word
    s = s.lower().replace("ﬃ", "ffi").replace("ﬄ", "ffl").replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return "".join(re.sub(r"th|fi|fl|ff", "", w) for w in re.findall(r"[a-z0-9]+", s))

def pages(book):
    f = CACHE / f"audit-{book}.txt"
    if not f.exists():
        subprocess.run(["pdftotext", "-layout", str(lk.BOOKS_DIR / lk.BOOKS[book][0]), str(f)],
                       check=True, stderr=subprocess.DEVNULL)
    return [norm(p) for p in f.read_text(errors="replace").split("\f")]

def offset(book, page):
    off = lk.BOOKS[book][1]
    return [o for first, o in off if page >= first][-1] if isinstance(off, list) else off

def classify(q, P, i):
    at = lambda j: 0 <= j < len(P)
    if q in P[i]: return "on page", None
    if at(i + 1) and q in P[i] + P[i + 1] and q not in P[i + 1]: return "runs onto next", None
    if at(i - 1) and q in P[i - 1] + P[i] and q not in P[i - 1]: return "starts on previous", i - 1
    for d in (-1, 1):
        if at(i + d) and q in P[i + d]: return "only on neighbour", i + d
    hits = [j for j in range(len(P)) if q in P[j]]
    if hits: return "elsewhere", hits[0]
    return "not found", None

BY_EYE = {"releaseit.per-visitor-server-state": "confirmed by eye (a pull-quote both PDF extractions scramble)"}
texts, tally, rows, rec = {}, Counter(), [], []
_ids = [l[4:].strip() for f in sorted((SKILL / "cards").glob("*.md")) for l in f.read_text().splitlines() if l.startswith("### ")]
_dup = sorted(k for k, v in Counter(_ids).items() if v > 1)  # E-044: the index keeps one card per ID silently
if _dup: sys.exit(f"DUPLICATE card IDs (lookup.py keeps only one of each): {', '.join(_dup)}")
for cid, block in lk.cards().items():
    book = cid.split(".")[0]
    src = re.search(r"^- source: .*?\"\)?, (?:pdf )?pp?\. (\d+)", block, re.M)
    ev = re.search(r'^- evidence: "(.+?)"(?:\s*\((?:pdf )?pp?\. (\d+)\))?\s*$', block, re.M)
    doc = re.search(r"^- source: .*\[doc ([a-z0-9-]+)\]", block, re.M)  # source line only
    if not (ev and (src or doc)):
        tally["no quote or page"] += 1; rows.append(f"{cid}: no quote or page"); continue
    if doc:  # web source (checked before the id prefix: ir.* has book and paper cards) saved in the skill's sources/ folder
        rel, off = lk.WEB[doc.group(1)]; f = SKILL / "sources" / rel
        if off is None:
            text, q = f.read_text(), norm(ev.group(1))
            kind = "on page" if q in norm(text) else "not found"
            tally[kind] += 1
            if kind != "on page": rows.append(f"{cid}: {kind} in {rel}")
            sec = re.search(r'^- source: .*?section "([^"]+)"', block, re.M)
            in_sec = bool(sec) and any(q in norm(x) for x in re.split(r"\n(?=## )", text)
                                       if norm(sec.group(1)) and norm(sec.group(1)) in norm(x.split("\n", 1)[0]))
            rec.append((cid, doc.group(1), f'section "{sec.group(1)}"' if sec else "whole document",
                        "in the cited section" if in_sec else ("in the saved copy" if kind == "on page" else "not found")))
            continue
        key = doc.group(1)
        if key not in texts:
            if rel.endswith(".txt"):  # page-numbered text saved in the skill
                texts[key] = [norm(p) for p in f.read_text().split("\f")]
            else:
                subprocess.run(["pdftotext", str(f), str(CACHE / f"audit-{key}.txt")], check=True)  # plain, as lookup.py page
                texts[key] = [norm(p) for p in (CACHE / f"audit-{key}.txt").read_text().split("\f")]
        P, cited = texts[key], int(src.group(1)); i = cited + off - 1
        kind, j = classify(norm(ev.group(1)), P, i); tally[kind] += 1
        if kind not in ("on page", "runs onto next"): rows.append(f"{cid}: cited {cited} -> {kind}")
        rec.append((cid, key, f"p. {cited}", kind))
        continue
    if book not in texts: texts[book] = pages(book)
    P, cited = texts[book], int(ev.group(2) or src.group(1))  # a page after the quote is the quote's own
    i = cited + offset(book, cited) - 1
    kind, j = classify(norm(ev.group(1)), P, i)
    if kind == "not found":  # -layout can split a pull-quote across columns; retry that page as plain text
        raw = subprocess.run(["pdftotext", "-f", str(i + 1), "-l", str(i + 2), str(lk.BOOKS_DIR / lk.BOOKS[book][0]), "-"],
                             capture_output=True, text=True).stdout
        if norm(ev.group(1)) in norm(raw): kind = "on page (plain text)"
    tally[kind] += 1
    rec.append((cid, book, f"p. {cited}", BY_EYE.get(cid, kind) if kind == "not found" else kind))
    if kind not in ("on page", "runs onto next", "on page (plain text)"):
        true_cited = None if j is None else j + 1 - offset(book, j + 1 - offset(book, cited))
        rows.append(f"{cid}: cited {cited} (pdf {i+1}) -> {kind}" + ("" if j is None else f" pdf {j+1}, i.e. cite {true_cited}"))
print("\n".join(rows)); print()
for k, v in tally.most_common(): print(f"{k}: {v}")
print("cards:", sum(tally.values()))
if len(sys.argv) > 2:  # E-028: ship the check results with the skill
    import datetime
    out = [f"# Written by agents/researcher/findings/cite-audit/audit.py on {datetime.date.today()}: for each card, where its evidence quote",
           "# was found when checked against the cited source. Books and web copies are not shipped; this record is.",
           "card\tsource\tcited\tresult\tchecked"]
    out += [f"{c}\t{k}\t{p}\t{r}\t{datetime.date.today()}" for c, k, p, r in rec]
    pathlib.Path(sys.argv[2]).write_text("\n".join(out) + "\n")
    print("record:", len(rec), "rows ->", sys.argv[2])
sys.exit(1 if tally["no quote or page"] or any(r == "not found" for *_, r in rec) else 0)  # E-089: a failure is an exit code
