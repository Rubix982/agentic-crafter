#!/usr/bin/env python3
"""E-056: print a company's pack without docs pages (docs, api, developers paths or subdomains), each page capped.
Run with python3 -I.  marketing.py SLUG [WORDS_PER_PAGE] [TOTAL]"""
import re, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
DOCS = re.compile(r"//(docs|developers?|api)\.|/(docs?|documentation|api|api-reference|developers?|reference)(/|$)", re.I)
slug = sys.argv[1]; per = int(sys.argv[2]) if len(sys.argv) > 2 else 700; cap = int(sys.argv[3]) if len(sys.argv) > 3 else 2200
t = (HERE / "sources/co" / slug / "pack.txt").read_text(errors="replace").replace("\x00", "")
used = 0
SEEN = set()  # 8-word passages already printed (menus, footers) are skipped
for part in re.split(r"(?m)^=== ", t):
    if not part.strip(): continue
    url, _, body = part.partition("\n")
    if DOCS.search(url): print(f"[held back: {url}]"); continue
    words, seen, keep, i = body.split(), SEEN, [], 0
    while i < len(words):
        g = " ".join(words[i:i + 8])
        if g in seen and len(words) - i >= 8: i += 8; continue
        seen.add(g); keep.append(words[i]); i += 1
    w = keep[:min(per, cap - used)]
    if not w: break
    used += len(w); print(f"## {url}\n{' '.join(w)}\n")
