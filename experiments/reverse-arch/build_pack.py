#!/usr/bin/env python3
"""E-054 signal pack: the company's pages from pages.json (careers, jobs, blog, engineering paths already left out by
probe.py), text only, capped at 12,000 words cut evenly across pages. Run with python3 -I.  build_pack.py SLUG [...]"""
import html, json, pathlib, re, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent; CAP = 12000
def text(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
for slug in sys.argv[1:]:
    d = HERE / "sources/co" / slug; urls = json.loads((d / "pages.json").read_text()); got = []
    for u in urls:
        time.sleep(1)
        r = subprocess.run(["curl", "-sS", "-L", "-m", "25", u], capture_output=True, text=True, errors="replace")
        t = text(r.stdout)
        if len(t.split()) > 30: got.append((u, t))
    per = CAP // max(1, len(got))
    pack = "\n\n".join(f"=== {u}\n" + " ".join(t.split()[:per]) for u, t in got)
    (d / "pack.txt").write_text(pack); print(slug, len(got), "pages", len(pack.split()), "words", flush=True)
