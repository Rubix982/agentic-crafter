#!/usr/bin/env python3
"""Coding-styles brain: how different programming schools answer the same coding decisions.

  lookup.py index                   one line per card: id | dial | ask
  lookup.py search TEXT...          top 10 cards for a coding decision (BM25)
  lookup.py show ID [ID...]         the whole card, plus where each quote was checked
  lookup.py example ID [ID...]      a runnable before-and-after example for the card (28 of 38 have one; run it to see the difference)
  lookup.py page sicp SECTION       SICP section text (e.g. 2.4.3), if the local copy exists
  lookup.py page cleancode|refactoring|hughes|tarpit|goos|welc|pragprog|pressman|coder|sommerville|cleanarch PAGE   the cited page, if the PDF exists
  lookup.py page king|minsky|wlaschin|seemann|hickey|metz|fowler|carmack|tef|quickcheck|fowlermocks|knuth|pike|go|armstrong|cardelli|gao|hickeyep|review [WORDS]   a saved article

Sources are not shipped. Without them, `page` prints the recorded checks from verified.tsv.
Books are read from ~/code/books (or SD_BOOKS_DIR); SICP from sources/sicp.txt next to this file."""
import math, os, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
BOOKS_DIR = pathlib.Path(os.environ.get("SD_BOOKS_DIR", pathlib.Path.home() / "code" / "books"))
SRC = HERE / "sources"
PDF = {"cleancode": (BOOKS_DIR / "Software Engineering/Clean Code - Robert C Martin.pdf", 31),
       "refactoring": (BOOKS_DIR / "Software Engineering/Refactoring - Improving The Design Of Existing  Code, Martin Fowler.pdf", 0),
       "hughes": (SRC / "hughes-whyfp.pdf", 0), "tarpit": (SRC / "tarpit.pdf", 0),
       "goos": (BOOKS_DIR / "Growing Object Oriented Software Guided by Tests.pdf", 25),
       "welc": (BOOKS_DIR / "Software Engineering/Working Effectively With Legacy Code.pdf", 23),
       "pragprog": (BOOKS_DIR / "Software Engineering/The Pragmatic Programmer - Andrew Hunt.pdf", 25),
       "pressman": (BOOKS_DIR / "Software Engineering/Roger S. Pressman_ Bruce R. Maxin - Software Engineering_ A Practitioner’s Approach-McGraw-Hill Education (2014).pdf", 31),
       "coder": (BOOKS_DIR / "Software Engineering/Clean Coder - Conduct Professional Programmers, Robert C Martin.pdf", 33),
       "sommerville": (BOOKS_DIR / "Software Engineering/Software Engineering - Ian Sommerville, 9E.pdf", 17),
       "cleanarch": (BOOKS_DIR / "Software Engineering/Clean Architecture - Robert C Martin.pdf", 0)}
TEXT = {"king": SRC / "king-parse-dont-validate.txt", "minsky": SRC / "minsky-effective-ml.txt",
        "wlaschin": SRC / "wlaschin-against-rop.txt", "seemann": SRC / "seemann-impureim.txt",
        "hickey": SRC / "hickey-simple-made-easy.txt", "metz": SRC / "metz-wrong-abstraction.txt", "fowler": SRC / "fowler-yagni.txt",
        "carmack": SRC / "carmack-inlined.txt", "tef": SRC / "tef-easy-to-delete.txt",
        "quickcheck": SRC / "quickcheck.txt", "fowlermocks": SRC / "fowler-mocks.txt",
        "knuth": SRC / "knuth-literate.txt", "pike": SRC / "pike-notes-c.txt",
        "go": SRC / "effective-go.txt", "armstrong": SRC / "armstrong-thesis.txt",
        "cardelli": SRC / "cardelli-typesystems.txt", "gao": SRC / "gao-typestudy.txt", "hickeyep": SRC / "hickey-effective-programs.txt",
        "review": SRC / "google-code-review.txt",
        "cockburn": SRC / "cockburn-williams-2000.txt", "peng": SRC / "peng-copilot-2023.txt",
        "metr": SRC / "metr-2025.txt", "metrupdate": SRC / "metr-2026.txt",
        "spolsky": SRC / "spolsky-never-rewrite.txt",
        "pearce": SRC / "pearce-copilot-2022.txt", "perry": SRC / "perry-ai-assistants-2023.txt",
        "owaspai": SRC / "owasp-secure-coding-ai.txt"}
URL = {"sicp": "https://github.com/sarabander/sicp-pdf (CC BY-SA 4.0)",
       "hughes": "https://www.cse.chalmers.se/~rjmh/Papers/whyfp.pdf", "tarpit": "https://curtclifton.net/papers/MoseleyMarks06a.pdf",
       "king": "https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/", "minsky": "https://blog.janestreet.com/effective-ml-revisited/",
       "wlaschin": "https://fsharpforfunandprofit.com/posts/against-railway-oriented-programming/", "seemann": "https://blog.ploeh.dk/2020/03/02/impureim-sandwich/",
       "hickey": "https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/SimpleMadeEasy.md", "metz": "https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction",
       "fowler": "https://martinfowler.com/bliki/Yagni.html", "carmack": "http://number-none.com/blow/john_carmack_on_inlined_code.html",
       "tef": "https://programmingisterrible.com/post/139222674273/write-code-that-is-easy-to-delete-not-easy-to",
       "quickcheck": "https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quick.pdf", "fowlermocks": "https://martinfowler.com/articles/mocksArentStubs.html",
       "knuth": "http://www.literateprogramming.com/knuthweb.pdf (The Computer Journal 27(2), 1984)",
       "pike": "http://doc.cat-v.org/bell_labs/pikestyle",
       "go": "https://go.dev/doc/effective_go", "armstrong": "https://erlang.org/download/armstrong_thesis_2003.pdf",
       "cardelli": "http://lucacardelli.name/papers/typesystems.pdf", "gao": "https://earlbarr.com/publications/typestudy.pdf",
       "hickeyep": "https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/EffectivePrograms.md",
       "review": "https://google.github.io/eng-practices/review/",
       "cockburn": "https://web.archive.org/web/20171201180542/https://collaboration.csc.ncsu.edu/laurie/Papers/XPSardinia.PDF (archived; original host no longer resolves)",
       "peng": "https://arxiv.org/abs/2302.06590", "metr": "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/",
       "metrupdate": "https://metr.org/blog/2026-02-24-uplift-update/",
       "spolsky": "https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/",
       "pearce": "https://arxiv.org/abs/2108.09293 (IEEE S&P 2022)", "perry": "https://arxiv.org/abs/2211.03622 (ACM CCS 2023)",
       "owaspai": "https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html (fetched 2026-12-05)"}
STOP = set("the and for with that this from into then than are was were not but its can each when what which who how one get has have had use does done more most less much such some same other just may should would could will".split())

def cards():
    out = {}
    for f in sorted((HERE / "cards").glob("*.md")):
        for block in re.split(r"\n### ", f.read_text())[1:]:
            out[block.split("\n", 1)[0].strip()] = block
    return out

def field(b, name):
    m = re.search(rf"^- {name}: (.+)$", b, re.M)
    return m.group(1).strip() if m else ""

def record():
    f = HERE / "verified.tsv"
    return [l.split("\t") for l in f.read_text().splitlines()[3:] if l] if f.exists() else []

def example_file(cid):
    return HERE / "examples" / (cid.removeprefix("style.").replace("-", "_") + ".py")


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"): print(__doc__); return
    cmd, args, cs = a[1], a[2:], cards()
    if cmd == "index":
        for cid, b in cs.items(): print(f"{cid} | {field(b, 'dial')} | {field(b, 'ask')[:110]}")
    elif cmd == "search":
        words = [w for w in re.findall(r"[a-z][a-z'-]{2,}", " ".join(args).lower()) if w not in STOP]
        low = {c: b.lower() for c, b in cs.items()}; n = len(low); avg = sum(map(len, low.values())) / n
        df = {w: sum(w in t for t in low.values()) for w in set(words)}
        sc = sorted((-sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * t.count(w) * 2.2 / (t.count(w) + 1.2 * (.25 + .75 * len(t) / avg))
                         for w in words if w in t), c) for c, t in low.items())
        for s, c in [x for x in sc if x[0] < 0][:10]: print(f"{c} | {field(cs[c], 'ask')[:110]}")
    elif cmd == "show":
        rec = record()
        for cid in args:
            b = cs.get(cid)
            if not b: print(f"## {cid}: not found (run: lookup.py index)"); continue
            print(f"## {b.rstrip()}")
            for c, src, cited, res, date in rec:
                if c == cid: print(f"checked: {src} {cited}: quote {res} ({date})")
            ex = example_file(cid)
            if ex.exists(): print(f"example: lookup.py example {cid} (runnable before and after)")
            print()
    elif cmd == "example":
        for cid in args:
            ex = example_file(cid)
            if not ex.exists(): print(f"## {cid}: no example (process cards have none; run: lookup.py index)\n"); continue
            print(f"## {cid} example: {ex.relative_to(HERE)} (run: python3 {ex})\n{ex.read_text()}")
    elif cmd == "page" and args:
        src = args[0]
        if src == "sicp":
            f = HERE / "sources" / "sicp.txt"
            want = args[1] if len(args) > 1 else ""
            if f.exists():
                secs = re.split(r"\n(?=## )", f.read_text())
                hits = [s for s in secs if re.match(r"##\s*" + re.escape(want) + r"\s", s)]
                print("\n".join(hits[:1]) or f"no section {want}"); return
            cited = f"§{want}"
        elif src in TEXT:
            words = [w.lower() for w in args[1:]]
            if TEXT[src].exists():
                secs = re.split(r"\n(?=## )", TEXT[src].read_text())
                hits = [x for x in secs if all(w in x[:200].lower() for w in words)] if words else secs
                print("\n".join(hits or ["no section matches"])); return
            cited = 'section "' + " ".join(args[1:]) + '"' if words else "whole article"
        else:
            path, off = PDF[src]; page = int(args[1]); cited = f"p. {page}"
            if path.exists():
                p = page + off
                print(subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), str(path), "-"], capture_output=True, text=True).stdout); return
        print(f"--- {src} {cited} is not on this machine (sources are not shipped with the skill).")
        if src in URL: print("source:", URL[src])
        rows = [r for r in record() if r[1] == src and (r[2] == cited or src in TEXT)]
        for c, s, p, res, date in rows: print(f"{c}: quote {res}, {p} (checked {date})")
        if not rows: print("no recorded check for this location")
    else:
        print(__doc__)

if __name__ == "__main__":
    main(sys.argv)
