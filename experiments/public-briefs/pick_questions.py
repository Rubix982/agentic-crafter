#!/usr/bin/env python3
"""E-051: rank candidate questions from the saved API responses in sources/raw/ by the rule in design.md.
Run with `python3 -I select.py`. Writes sources/candidates-{company,system,code}.json (gitignored: third-party text)
and prints rank, score, length, URL and title for screening. Deterministic: ties broken by id."""
import gzip, html, json, pathlib, re
from html.parser import HTMLParser
HERE = pathlib.Path(__file__).resolve().parent
RAW = HERE / "sources" / "raw"
LO, HI = 1767225600, 1796083200          # 2026-01-01 to 2026-12-01 UTC (exclusive)

class Text(HTMLParser):
    """HTML to plain text; <pre> blocks become fenced code, <code> inline becomes backticks."""
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.pre = 0
    def handle_starttag(self, tag, attrs):
        if tag == "pre": self.pre += 1; self.out.append("\n```\n")
        elif tag == "code" and not self.pre: self.out.append("`")
        elif tag in ("p", "br", "div", "blockquote", "h1", "h2", "h3", "h4"): self.out.append("\n\n" if tag != "br" else "\n")
        elif tag == "li": self.out.append("\n- ")
    def handle_endtag(self, tag):
        if tag == "pre": self.pre -= 1; self.out.append("\n```\n")
        elif tag == "code" and not self.pre: self.out.append("`")
    def handle_data(self, d): self.out.append(d)
def text(h):
    p = Text(); p.feed(h or ""); t = "".join(p.out)
    return re.sub(r"\n{3,}", "\n\n", t).strip()

def load(f):
    b = f.read_bytes()
    try: return json.loads(b)
    except ValueError: pass
    try: return json.loads(gzip.decompress(b))
    except (OSError, ValueError):
        print(f"skipped unreadable {f.name}"); return {}

def hn():
    seen = {}
    for f in sorted(RAW.glob("hn-*.json")):
        for h in load(f).get("hits", []):
            seen[h["objectID"]] = h
    out = []
    for i, h in seen.items():
        t = text(h.get("story_text"))
        if LO <= h["created_at_i"] < HI and (h.get("points") or 0) >= 5 and len(t.split()) >= 100:
            out.append({"id": i, "url": f"https://news.ycombinator.com/item?id={i}", "title": h["title"],
                        "score": h["points"], "words": len(t.split()), "text": t})
    return sorted(out, key=lambda x: (-x["score"], int(x["id"])))

def se(site, keep):
    seen = {}
    for f in sorted(RAW.glob(f"se-{site}-*.json")):
        for q in load(f).get("items", []):
            seen[q["question_id"]] = q
    out = []
    for i, q in seen.items():
        t = text(q.get("body"))
        if LO <= q["creation_date"] < HI and q["score"] >= 2 and keep(t):
            out.append({"id": i, "url": q["link"], "title": html.unescape(q["title"]), "score": q["score"],
                        "words": len(t.split()), "chars": len(t), "tags": q["tags"], "text": t})
    return sorted(out, key=lambda x: (-x["score"], x["id"]))

if __name__ == "__main__":
    sets = {"company": hn(), "system": se("softwareengineering", lambda t: len(t.split()) >= 100),
            "code": se("codereview", lambda t: len(t) <= 8000)}
    for name, c in sets.items():
        (HERE / "sources" / f"candidates-{name}.json").write_text(json.dumps(c, indent=1, ensure_ascii=False))
        print(f"\n== {name}: {len(c)} candidates")
        for k, x in enumerate(c[:20], 1):
            print(f"{k:2} {x['score']:4} {x['words']:5}w  {x['url']}  {x['title'][:90]}")
