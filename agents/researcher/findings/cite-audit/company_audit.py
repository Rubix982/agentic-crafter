#!/usr/bin/env python3
"""R-039: check every evidence quote on company-brain cards at its cited page or in its cited article (from style_audit.py).
Usage: style_audit.py [RECORD.tsv]
Evidence lines look like:  - "quote" [sicp §2.4.3] | [cleancode p. 97] | [refactoring p. 68]"""
import datetime, os, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[4]
CARDS = ROOT / "company-brain" / "cards"
SICP = ROOT / "agents/researcher/findings/web-sources/sicp/sicp.txt"
BOOKS = pathlib.Path(os.environ.get("SD_BOOKS_DIR", pathlib.Path.home() / "code/books"))
CO = ROOT / "agents/researcher/findings/web-sources/company"
PDF = {"lean": (BOOKS / "Finance & Enterpreunership/The Lean Startup - Erick Ries.pdf", 0),
       "sprint": (BOOKS / "Entrepreunership/Sprint, How To Solve Big Problems And Test New Ideas In Just Five Days - Jake Knapp.pdf", 0),
       "zero": (BOOKS / "Finance & Enterpreunership/Zero To One - Peter Thiel, Blake Masters.pdf", 0),
       "chasm": (BOOKS / "Entrepreunership/Crossing The Chasm, Marketing & Selling High-Tech Products To Mainstream Customers - Geoffery A. Moore.pdf", 0),
       "innov": (BOOKS / "Entrepreunership/The Innovators Dilemma, When New Technologies Cause Great Firms To Fail Management Of Innovation & Change Series - Clayton M. Christensen.pdf", 0),
       "pmba": (BOOKS / "Entrepreunership/Kaufman J. The Personal MBA - Master the Art of Business.pdf", 0),
       "hard": (BOOKS / "Entrepreunership/The Hard Thing About Hard Things,  Building a Business When There Are No Easy Answers - Ben Hororwitz.pdf", 0),
       "goal": (BOOKS / "Entrepreunership/Theory Of Constraints - Eliyahu M. Goldratt.pdf", 0),
       "koch": (BOOKS / "Finance & Enterpreunership/The 80⁄20 Principle: The Secret to Achieving More With Less.pdf", 0),
       "tfs": (BOOKS / "Entrepreunership/Thinking Fast & Slow - Daniel Kahneman-.pdf", 0),
       "tis": (BOOKS / "Entrepreunership/Thiking In Systems, A Primer - Donella H. Meadows.pdf", 0),
       "gmm": (BOOKS / "Entrepreunership/The Great Mental Models, General Thinking Concepts - Farnam Street.pdf", 0),
       "five": (BOOKS / "Software Project Management/The Five Dysfunctions of a Team.pdf", 12),
       "ship": (BOOKS / "Software Project Management/Turn the Ship Around! - A True Story of Turning Followers into Leaders.pdf", 0),
       "ci": (BOOKS / "Entrepreunership/Cracked It! How To Solve Big Problems And Sell Solutions Like Top Strategy Consultants - Bernard Garrette, Corey Philips, Olivier Sibony.pdf", 17),
       "coder": (BOOKS / "Software Engineering/Clean Coder - Conduct Professional Programmers, Robert C Martin.pdf", 33),
       "sommerville": (BOOKS / "Software Engineering/Software Engineering - Ian Sommerville, 9E.pdf", 17),
       "cleanagile": (BOOKS / "Software Engineering/Clean Agile - Robert C Martin.pdf", 0),
       "scholtes": (BOOKS / "Philosoph/Leaders Handbook, Peter R. Scholtes.pdf", 17),
       "mmm": (BOOKS / "Software Project Management/The Mythical Man Month - Essays on Software Engineering, Anniversary Edition 2E, Brooks 1974.pdf", 14),
       "carnegie": (BOOKS / "Entrepreunership/How To Win Friends And Influence People - Dale Carnegie.pdf", 0),
       "g2g": (BOOKS / "Philosoph/Good To Great, Jim Collins.pdf", 0),
       "drive": (BOOKS / "Philosoph/Drive, Surprising Truth About What Motivates Us - Daniel H Pink.pdf", 0),
       "lopp": (BOOKS / "Software Project Management/Managing Humans, Biting And Humrous Tales Of A Software Engineering Manager - Michael Lopp.pdf", 0),
       "ctci": (BOOKS / "Interviews/Cracking The Coding Interview - 189 Programming Questions & Solutions, 6E.pdf", 0)}
TEXT = {k: CO / f for k, f in {"wiki-lovable": "wiki-lovable.txt", "wiki-anysphere": "wiki-anysphere.txt", "lobster-w26": "lobster-w26.txt",
                               "gtm-polsia": "gtm-polsia.txt", "skeptic-polsia": "skeptic-311-polsia.txt",
                               "wiki-harvey": "wiki-harvey.txt", "cnbc-harvey": "cnbc-harvey-2026-03.txt", "harvey-2026-09": "harvey-2026-09.txt",
                               "businesscloud-lovable": "businesscloud-lovable.txt",
                               "fin-facts": "batch3/fin-facts.txt", "cursor-pricing-2025": "batch3/cursor-pricing-2025.txt",
                               "tc-melius": "batch3/tc-melius.txt", "tc-fde-2026": "batch3/tc-fde-2026.txt",
                               "tc-ai-graveyard": "batch4/tc-ai-graveyard.txt", "tc-base44": "batch4/tc-base44.txt",
                               "wix-base44": "batch4/wix-base44.txt", "wiki-thinking-machines": "batch4/wiki-thinking-machines.txt",
                               "metr-2025": "batch5/metr-2025.txt", "metr-2026": "batch5/metr-2026.txt", "dora-2025": "batch5/dora-2025.txt",
                               "wiz-moltbook": "batch5/wiz-moltbook.txt", "nvd-lovable": "batch5/nvd-lovable.txt",
                               "gallup-2025": "batch6/gallup-2025.txt",
                               "pew-ai-summaries-2025": "batch7/pew-ai-summaries-2025.txt", "google-ai-clicks-2025": "batch7/google-ai-clicks-2025.txt",
                               "gsc-ai-features": "batch7/gsc-ai-features.txt",
                               "kuvaas-2025": "batch8/kuvaas-2025.txt", "lex-pichai-2025": "batch8/lex-pichai-2025.txt",
                               "pmarca-pmf-2007": "batch9/pmarca-pmf-2007.txt", "vohra-superhuman-2018": "batch9/vohra-superhuman-2018.txt",
                               "revenuecat-ai-retention-2026": "batch9/revenuecat-ai-retention-2026.txt",
                               "usc-83": "batch9/usc-83.txt", "irs-f15620-2025": "batch9/irs-f15620-2025.txt",
                               "pg-dont-scale-2013": "batch9/pg-dont-scale-2013.txt",
                               "yc-safe-guide": "batch9/yc-safe-guide.txt",
                               "pg-aord-2015": "batch9/pg-aord-2015.txt", "pg-pinch-2014": "batch9/pg-pinch-2014.txt",
                               "a16z-charts-2026-09": "batch9/a16z-charts-2026-09.txt",
                               "pg-fr-2013": "batch9/pg-fr-2013.txt", "wsgr-q1-2026": "batch9/wsgr-q1-2026.txt",
                               "pg-growth-2012": "batch9/pg-growth-2012.txt",
                               "yc-faq": "batch9/yc-faq.txt", "irs-corporations": "batch9/irs-corporations.txt", "irs-llc": "batch9/irs-llc.txt",
                               "irs-i5472-2024": "batch9/irs-i5472-2024.txt", "de-annual-report": "batch9/de-annual-report.txt",
                               "de-franchise-methods": "batch9/de-franchise-methods.txt",
                               "pg-ramen-2009": "batch9/pg-ramen-2009.txt",
                               "gu-technology-2021": "batch10/gu-technology-2021.txt", "wonderly-pricing": "batch10/wonderly-pricing.txt",
                               "cursor-spacex-2026": "batch11/cursor-joining-spacex.txt", "cursor-home": "batch11/cursor-home.txt",
                               "salesforce-fin-2026": "batch11/salesforce-fin-2026.txt", "fin-pricing": "batch11/fin-pricing.txt",
                               "uscop-ai-part2-2025": "batch9/uscop-ai-part2-2025.txt", "thaler-2025": "batch9/thaler-2025.txt"}.items()}
TEXT["anthropic-agents"] = ROOT / "system-design-brain/sources/llm-anthropic-agents.txt"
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
            for m in re.finditer(r'^  - "(.+)" \[(sicp §([\d.]+)|([a-z0-9-]+) p\. (\d+)|([a-z0-9-]+)(?: section "([^"]+)")?)\]\s*$', block, re.M):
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
        out = [f"# Written by agents/researcher/findings/cite-audit/company_audit.py on {today}: where each card's evidence quote",
               "# was found when checked against the cited source. The sources are not shipped; this record is.",
               "card\tsource\tcited\tresult\tchecked"] + [f"{c}\t{s}\t{p}\t{r}\t{today}" for c, s, p, r in rec]
        pathlib.Path(sys.argv[1]).write_text("\n".join(out) + "\n"); print("record ->", sys.argv[1])

FAILED = 0
if __name__ == "__main__":
    main()
    sys.exit(1 if FAILED else 0)  # E-089: a failure is an exit code, so tools/check.py can rely on it
