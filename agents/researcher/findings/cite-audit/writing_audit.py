#!/usr/bin/env python3
"""R-198: check every evidence quote on writing-brain cards in its cited saved source (whole document).
Usage: writing_audit.py [RECORD.tsv]      Evidence lines look like:  - "quote" [key]
The source for [key] is writing-brain/sources/<key>.txt, so there is no map to keep in step.
Text is NFKC-normalised and reduced to letters and digits, so quotes and dashes match either way."""
import datetime, pathlib, re, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[4]
BRAIN = ROOT / "writing-brain"
def norm(s):
    s = unicodedata.normalize("NFKC", s)
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
rows, bad, cache = [], 0, {}
for f in sorted((BRAIN / "cards").glob("*.md")):
    for block in re.split(r"\n### ", f.read_text())[1:]:
        cid = block.split("\n", 1)[0].strip()
        ev = block.split("\n- evidence:", 1)[1] if "\n- evidence:" in block else ""
        for q, key in re.findall(r'^\s*- "(.+)" \[([a-z0-9-]+)\]\s*$', ev, re.M):
            src = BRAIN / "sources" / f"{key}.txt"
            if key not in cache:  # also try with PDF line-end hyphens dropped ("ap- proximately")
                t = src.read_text(errors="replace") if src.exists() else None
                cache[key] = None if t is None else (norm(t), norm(re.sub(r"(\w)-\s+(\w)", r"\1\2", t)))
            found = cache[key] is not None and any(norm(q) in c for c in cache[key])
            bad += not found; rows.append((cid, key, "whole document", "in the saved document" if found else "not found"))
            if not found: print("NOT FOUND:", cid, key, q[:90])
# Strict pass: the loose match above ignores punctuation and case. Here each quote must appear character for
# character, allowing only whitespace (line breaks) to differ; then with curly and straight quotes and dashes unified.
TYPO = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", " ": " "})
def ws(s): return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", s)).strip()
def dehyph(s): return re.sub(r"(\w)- (\w)", r"\1-\2", s)  # a hyphen at a PDF line end, kept ("lead-in")
def unhyph(s): return re.sub(r"(\w)- (\w)", r"\1\2", s)     # or dropped ("ap- proximately")
strict = {"exact": 0, "quote marks or dashes only": 0, "words or punctuation differ": 0}
raw = {}
for f in sorted((BRAIN / "cards").glob("*.md")):
    for block in re.split(r"\n### ", f.read_text())[1:]:
        cid = block.split("\n", 1)[0].strip()
        ev = block.split("\n- evidence:", 1)[1] if "\n- evidence:" in block else ""
        for q, key in re.findall(r'^\s*- "(.+)" \[([a-z0-9-]+)\]\s*$', ev, re.M):
            if key not in raw:
                t = (BRAIN / "sources" / f"{key}.txt"); raw[key] = ws(t.read_text(errors="replace")) if t.exists() else ""
            src, qq = raw[key], ws(q)
            if qq in src or qq in dehyph(src) or qq in unhyph(src): strict["exact"] += 1
            elif qq.translate(TYPO) in src.translate(TYPO) or qq.translate(TYPO) in dehyph(src).translate(TYPO): strict["quote marks or dashes only"] += 1
            else: strict["words or punctuation differ"] += 1; print("DIFFERS:", cid, key, q[:100])
print("strict:", "; ".join(f"{k}: {v}" for k, v in strict.items()))
today = datetime.date.today().isoformat()
# Every source a card cites needs a link in lookup.py, or `lookup.py page KEY` cannot point to it.
urls = set(re.findall(r'"([a-z0-9-]+)": "https?://', (BRAIN / "lookup.py").read_text()))
for key in sorted({k for _, k, _, _ in rows} - urls):
    bad += 1; print(f"NO LINK: [{key}] is cited but has no URL in writing-brain/lookup.py; add it to URL there")
print(f"quotes: {len(rows)}; not found: {bad}")
if len(sys.argv) > 1:
    out = [f"# Written by agents/researcher/findings/cite-audit/writing_audit.py on {today}: where each card's evidence quote",
           "# was found when checked against the cited source. The sources are not shipped; this record is.",
           "card\tsource\tcited\tresult\tchecked"] + ["\t".join(r + (today,)) for r in rows]
    pathlib.Path(sys.argv[1]).write_text("\n".join(out) + "\n"); print("record ->", sys.argv[1])
sys.exit(1 if bad else 0)
