#!/usr/bin/env python3
"""R-036: check every evidence quote on coding-styles-brain cards at its cited section or page.
Usage: style_audit.py [RECORD.tsv]
Evidence lines look like:  - "quote" [sicp §2.4.3] | [cleancode p. 97] | [refactoring p. 68]"""
import datetime, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[4]
CARDS = ROOT / "coding-styles-brain" / "cards"
SICP = ROOT / "agents/researcher/findings/web-sources/sicp/sicp.txt"
BOOKS = pathlib.Path(os.environ.get("SD_BOOKS_DIR", pathlib.Path.home() / "code/books"))
FP = ROOT / "agents/researcher/findings/web-sources/fp"
PDF = {"cleancode": (BOOKS / "Software Engineering/Clean Code - Robert C Martin.pdf", 31),
       "refactoring": (BOOKS / "Software Engineering/Refactoring - Improving The Design Of Existing  Code, Martin Fowler.pdf", 0),
       "hughes": (FP / "hughes-whyfp.pdf", 0), "tarpit": (FP / "tarpit.pdf", 0),
       "goos": (BOOKS / "Growing Object Oriented Software Guided by Tests.pdf", 25),
       "welc": (BOOKS / "Software Engineering/Working Effectively With Legacy Code.pdf", 23)}
PDF["pragprog"] = (BOOKS / "Software Engineering/The Pragmatic Programmer - Andrew Hunt.pdf", 25)
PDF["pressman"] = (BOOKS / "Software Engineering/Roger S. Pressman_ Bruce R. Maxin - Software Engineering_ A Practitioner’s Approach-McGraw-Hill Education (2014).pdf", 31)
PDF["coder"] = (BOOKS / "Software Engineering/Clean Coder - Conduct Professional Programmers, Robert C Martin.pdf", 33)
PDF["sommerville"] = (BOOKS / "Software Engineering/Software Engineering - Ian Sommerville, 9E.pdf", 17)
PDF["cleanarch"] = (BOOKS / "Software Engineering/Clean Architecture - Robert C Martin.pdf", 0)
TEXT = {k: FP / f for k, f in {"king": "king-parse-dont-validate.txt", "minsky": "minsky-effective-ml.txt",
                               "wlaschin": "wlaschin-against-rop.txt", "seemann": "seemann-impureim.txt"}.items()}
SIMPLE = ROOT / "agents/researcher/findings/web-sources/simple"
TEXT.update({k: SIMPLE / f for k, f in {"hickey": "hickey-simple-made-easy.txt", "metz": "metz-wrong-abstraction.txt",
                                        "fowler": "fowler-yagni.txt", "carmack": "carmack-inlined.txt", "tef": "tef-easy-to-delete.txt"}.items()})
TESTING = ROOT / "agents/researcher/findings/web-sources/testing"
TEXT.update({"quickcheck": TESTING / "quickcheck/quick.txt", "fowlermocks": TESTING / "fowler-mocks/mocks.txt"})
TEXT.update({"knuth": ROOT / "agents/researcher/findings/web-sources/coding/knuth/knuth-raw.txt"})
TEXT.update({"pike": ROOT / "agents/researcher/findings/web-sources/coding/pike/page.txt"})
TEXT.update({"go": ROOT / "agents/researcher/findings/web-sources/coding/go/page.txt", "armstrong": ROOT / "agents/researcher/findings/web-sources/coding/armstrong/thesis.txt"})
TEXT.update({"cardelli": ROOT / "agents/researcher/findings/web-sources/coding/cardelli/ts.txt", "gao": ROOT / "agents/researcher/findings/web-sources/coding/gao/ts.txt", "hickeyep": ROOT / "agents/researcher/findings/web-sources/coding/hickeyep/ep.md"})
TEXT.update({"review": ROOT / "agents/researcher/findings/web-sources/coding/review/review.txt"})
TEXT.update({"owaspai": ROOT / "agents/researcher/findings/web-sources/coding/owasp-ai/owasp-ai.txt"})  # R-181
TEXT.update({k: ROOT / "agents/researcher/findings/web-sources/coding" / f for k, f in {"cockburn": "cockburn/paper.txt", "peng": "peng/paper.txt", "metr": "metr/metr-2025.txt", "metrupdate": "metr/metr-2026.txt", "spolsky": "spolsky/page.txt", "pearce": "pearce/paper.txt", "perry": "perry/paper.txt"}.items()})
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "’": "'"}

def norm(s):  # alphanumerics only; drop letter pairs the SICP PDF loses as ligatures (th, ft, tt, fi, fl, ff), per word
    for a, b in LIG.items(): s = s.replace(a, b)
    return "".join(re.sub(r"th|ft|tt|fi|fl|ff", "", w) for w in re.findall(r"[a-z0-9]+", s.lower()))

def sicp_sections():
    raw = SICP.read_text(errors="replace")
    heads = [(m.start(), m.group(1)) for m in re.finditer(r"(?m)^\s*(\d\.\d(?:\.\d)?)\s+[A-Z][^\n]*$", raw) if m.start() > 30000]
    secs = {}
    for k, (pos, num) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else len(raw)
        secs.setdefault(num, raw[pos:end])
    return secs, raw

def pdf_pages(book, printed):
    path, off = PDF[book]; p = printed + off
    out = []
    for q in (p, p + 1):
        out.append(subprocess.run(["pdftotext", "-layout", "-f", str(q), "-l", str(q), str(path), "-"],
                                  capture_output=True, text=True).stdout)
    return out

def main():
    from collections import Counter  # E-044: the index keeps one card per ID silently, so fail on duplicates here
    ids = [l[4:].strip() for f in sorted(CARDS.glob("*.md")) for l in f.read_text().splitlines() if l.startswith("### ")]
    dup = sorted(k for k, v in Counter(ids).items() if v > 1)
    if dup: sys.exit(f"DUPLICATE card IDs (lookup.py keeps only one of each): {', '.join(dup)}")
    secs, raw = sicp_sections()
    rec, tally = [], {}
    for f in sorted(CARDS.glob("*.md")):
        for block in re.split(r"\n### ", f.read_text())[1:]:
            cid = block.split("\n", 1)[0].strip()
            for m in re.finditer(r'^  - "(.+)" \[(sicp §([\d.]+)|([a-z]+) p\. (\d+)|([a-z]+)(?: section "([^"]+)")?)\]\s*$', block, re.M):
                q = norm(m.group(1))
                if m.group(6):  # saved web article: the named section if given, else the whole text
                    src, sec = m.group(6), m.group(7); text = TEXT[src].read_text(errors="replace")
                    cited = f'section "{sec}"' if sec else "whole article"
                    parts = [x for x in re.split(r"\n(?=## )", text) if sec and norm(sec) in norm(x.split("\n", 1)[0])]
                    res = "in the cited section" if any(q in norm(x) for x in parts) else ("in the article" if q in norm(text) else "not found")
                elif m.group(3):
                    cited, src = f"§{m.group(3)}", "sicp"
                    sec = secs.get(m.group(3), "")
                    res = "in the cited section" if q in norm(sec) else ("elsewhere in the book" if q in norm(raw) else "not found")
                else:
                    src, cited = m.group(4), f"p. {m.group(5)}"
                    a, b = pdf_pages(src, int(m.group(5)))
                    res = "on page" if q in norm(a) else ("runs onto next" if q in norm(a + b) else "not found")
                tally[res] = tally.get(res, 0) + 1
                rec.append((cid, src, cited, res))
                if res not in ("on page", "runs onto next", "in the cited section", "in the article"): print(f"{cid}: {src} {cited} -> {res}")
    for k, v in sorted(tally.items()): print(f"{k}: {v}")
    print("quotes:", len(rec))
    global FAILED; FAILED = sum(1 for *_, r in rec if r not in ("on page", "runs onto next", "in the cited section", "in the article"))
    if len(sys.argv) > 1:
        today = datetime.date.today()
        out = [f"# Written by agents/researcher/findings/cite-audit/style_audit.py on {today}: where each card's evidence quote",
               "# was found when checked against the cited source. The sources are not shipped; this record is.",
               "card\tsource\tcited\tresult\tchecked"] + [f"{c}\t{s}\t{p}\t{r}\t{today}" for c, s, p, r in rec]
        pathlib.Path(sys.argv[1]).write_text("\n".join(out) + "\n"); print("record ->", sys.argv[1])

FAILED = 0
if __name__ == "__main__":
    main()
    sys.exit(1 if FAILED else 0)  # E-089: a failure is an exit code, so tools/check.py can rely on it
