#!/usr/bin/env python3
"""Company brain: founder decisions, with classic books set against companies funded in 2025-2026.

  lookup.py index                   one line per card: id | dial | ask
  lookup.py search TEXT...          top 10 cards for a decision (BM25)
  lookup.py show ID [ID...]         the whole card, plus where each quote was checked
  lookup.py page lean|sprint|zero|innov|chasm|pmba|hard|goal|koch|tfs|tis|gmm|five|ship|ci|coder PAGE      the cited PDF page, if the book is on this machine
  lookup.py page wiki-lovable|wiki-anysphere|lobster-w26|gtm-polsia|skeptic-polsia   a saved article

Sources are not shipped. Without them, `page` prints the recorded checks from verified.tsv and the URL.
Books are read from ~/code/books (or SD_BOOKS_DIR)."""
import math, os, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
BOOKS_DIR = pathlib.Path(os.environ.get("SD_BOOKS_DIR", pathlib.Path.home() / "code" / "books"))
SRC = HERE / "sources"
PDF = {"lean": (BOOKS_DIR / "Finance & Enterpreunership/The Lean Startup - Erick Ries.pdf", 0),
       "sprint": (BOOKS_DIR / "Entrepreunership/Sprint, How To Solve Big Problems And Test New Ideas In Just Five Days - Jake Knapp.pdf", 0),
       "zero": (BOOKS_DIR / "Finance & Enterpreunership/Zero To One - Peter Thiel, Blake Masters.pdf", 0),
       "chasm": (BOOKS_DIR / "Entrepreunership/Crossing The Chasm, Marketing & Selling High-Tech Products To Mainstream Customers - Geoffery A. Moore.pdf", 0),
       "innov": (BOOKS_DIR / "Entrepreunership/The Innovators Dilemma, When New Technologies Cause Great Firms To Fail Management Of Innovation & Change Series - Clayton M. Christensen.pdf", 0),
       "pmba": (BOOKS_DIR / "Entrepreunership/Kaufman J. The Personal MBA - Master the Art of Business.pdf", 0),
       "hard": (BOOKS_DIR / "Entrepreunership/The Hard Thing About Hard Things,  Building a Business When There Are No Easy Answers - Ben Hororwitz.pdf", 0),
       "goal": (BOOKS_DIR / "Entrepreunership/Theory Of Constraints - Eliyahu M. Goldratt.pdf", 0),
       "koch": (BOOKS_DIR / "Finance & Enterpreunership/The 80⁄20 Principle: The Secret to Achieving More With Less.pdf", 0),
       "tfs": (BOOKS_DIR / "Entrepreunership/Thinking Fast & Slow - Daniel Kahneman-.pdf", 0),
       "tis": (BOOKS_DIR / "Entrepreunership/Thiking In Systems, A Primer - Donella H. Meadows.pdf", 0),
       "gmm": (BOOKS_DIR / "Entrepreunership/The Great Mental Models, General Thinking Concepts - Farnam Street.pdf", 0),
       "five": (BOOKS_DIR / "Software Project Management/The Five Dysfunctions of a Team.pdf", 12),
       "ship": (BOOKS_DIR / "Software Project Management/Turn the Ship Around! - A True Story of Turning Followers into Leaders.pdf", 0),
       "ci": (BOOKS_DIR / "Entrepreunership/Cracked It! How To Solve Big Problems And Sell Solutions Like Top Strategy Consultants - Bernard Garrette, Corey Philips, Olivier Sibony.pdf", 17),
       "coder": (BOOKS_DIR / "Software Engineering/Clean Coder - Conduct Professional Programmers, Robert C Martin.pdf", 33),
       "sommerville": (BOOKS_DIR / "Software Engineering/Software Engineering - Ian Sommerville, 9E.pdf", 17),
       "cleanagile": (BOOKS_DIR / "Software Engineering/Clean Agile - Robert C Martin.pdf", 0),
       "scholtes": (BOOKS_DIR / "Philosoph/Leaders Handbook, Peter R. Scholtes.pdf", 17),
       "mmm": (BOOKS_DIR / "Software Project Management/The Mythical Man Month - Essays on Software Engineering, Anniversary Edition 2E, Brooks 1974.pdf", 14),
       "carnegie": (BOOKS_DIR / "Entrepreunership/How To Win Friends And Influence People - Dale Carnegie.pdf", 0),
       "g2g": (BOOKS_DIR / "Philosoph/Good To Great, Jim Collins.pdf", 0),
       "drive": (BOOKS_DIR / "Philosoph/Drive, Surprising Truth About What Motivates Us - Daniel H Pink.pdf", 0),
       "lopp": (BOOKS_DIR / "Software Project Management/Managing Humans, Biting And Humrous Tales Of A Software Engineering Manager - Michael Lopp.pdf", 0),
       "ctci": (BOOKS_DIR / "Interviews/Cracking The Coding Interview - 189 Programming Questions & Solutions, 6E.pdf", 0)}
TEXT = {k: SRC / f"{k}.txt" for k in ("wiki-lovable", "wiki-anysphere", "lobster-w26", "gtm-polsia", "skeptic-polsia",
                                         "wiki-harvey", "cnbc-harvey", "harvey-2026-09", "businesscloud-lovable",
                                         "fin-facts", "cursor-pricing-2025", "tc-melius", "tc-fde-2026",
                                         "tc-ai-graveyard", "tc-base44", "wix-base44", "wiki-thinking-machines",
                                         "metr-2025", "metr-2026", "dora-2025", "wiz-moltbook", "nvd-lovable",
                                         "gallup-2025", "anthropic-agents",
                                         "pew-ai-summaries-2025", "google-ai-clicks-2025", "gsc-ai-features",
                                         "kuvaas-2025", "lex-pichai-2025",
                                         "pmarca-pmf-2007", "vohra-superhuman-2018", "revenuecat-ai-retention-2026",
                                         "usc-83", "irs-f15620-2025", "pg-dont-scale-2013", "yc-safe-guide",
                                         "pg-aord-2015", "pg-pinch-2014", "a16z-charts-2026-09",
                                         "pg-fr-2013", "wsgr-q1-2026", "pg-growth-2012",
                                         "yc-faq", "irs-corporations", "irs-llc", "irs-i5472-2024", "de-annual-report", "de-franchise-methods",
                                         "pg-ramen-2009", "uscop-ai-part2-2025", "thaler-2025", "gu-technology-2021", "wonderly-pricing", "cursor-spacex-2026", "cursor-home", "salesforce-fin-2026", "fin-pricing")}
URL = {"wiki-lovable": "https://en.wikipedia.org/wiki/Lovable_(company)", "wiki-anysphere": "https://en.wikipedia.org/wiki/Anysphere",
       "lobster-w26": "https://lobstercap.substack.com/p/ycs-record-breaking-w26-demo-day",
       "gtm-polsia": "https://thegtmnewsletter.substack.com/p/gtm-192-ai-operating-system-solo-founder-ben-cera-polsia",
       "skeptic-polsia": "https://www.311institute.com/polsia-solo-founder-with-no-employees-raises-30m-at-250m-valuation/",
       "wiki-harvey": "https://en.wikipedia.org/wiki/Harvey_(software)", "cnbc-harvey": "https://www.cnbc.com/2026/03/25/legal-ai-startup-harvey-raises-200-million-at-11-billion-valuation.html",
       "harvey-2026-09": "https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence",
       "businesscloud-lovable": "https://businesscloud.co.uk/opinion/lovable-the-13bn-power-of-word-of-mouth/",
       "fin-facts": "https://fin.ai/ai-instructions", "cursor-pricing-2025": "https://cursor.com/blog/june-2025-pricing",
       "tc-melius": "https://techcrunch.com/2026/10/06/ex-ramp-engineers-raise-20m-for-platform-melius-after-scrapping-their-first-product/",
       "tc-fde-2026": "https://techcrunch.com/2026/07/30/forward-deployed-engineers-are-the-ai-industrys-latest-talent-obsession/",
       "tc-ai-graveyard": "https://techcrunch.com/2026/11/14/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/",
       "tc-base44": "https://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash",
       "wix-base44": "https://www.wix.com/press-room/home/post/wix-further-expands-into-vibe-coding-with-acquisition-of-base44-a-hyper-growth-startup-that-simplif",
       "wiki-thinking-machines": "https://en.wikipedia.org/wiki/Thinking_Machines_Lab",
       "metr-2025": "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/",
       "metr-2026": "https://metr.org/blog/2026-02-24-uplift-update/",
       "dora-2025": "https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf",
       "wiz-moltbook": "https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys",
       "nvd-lovable": "https://nvd.nist.gov/vuln/detail/CVE-2025-48757",
       "gallup-2025": "https://www.gallup.com/workplace/659279/global-engagement-falls-second-time-2009.aspx",
       "pew-ai-summaries-2025": "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/",
       "google-ai-clicks-2025": "https://blog.google/products/search/ai-search-driving-more-queries-higher-quality-clicks/",
       "gsc-ai-features": "https://developers.google.com/search/docs/appearance/ai-features",
       "kuvaas-2025": "https://selfdeterminationtheory.org/wp-content/uploads/2025/09/2025_KuvaasDing_Pay_PrePrint.pdf (published: https://doi.org/10.1111/joop.70055)",
       "lex-pichai-2025": "https://lexfridman.com/sundar-pichai-transcript/",
       "pmarca-pmf-2007": "https://pmarchive.com/guide_to_startups_part4.html",
       "vohra-superhuman-2018": "https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/",
       "revenuecat-ai-retention-2026": "https://www.revenuecat.com/blog/growth/ai-app-retention-study",
       "usc-83": "https://www.law.cornell.edu/uscode/text/26/83 (26 U.S.C. 83, Cornell LII)",
       "irs-f15620-2025": "https://www.irs.gov/pub/irs-pdf/f15620.pdf (Form 15620, Rev. April 2025)",
       "pg-dont-scale-2013": "https://paulgraham.com/ds.html",
       "yc-safe-guide": "https://www.ycombinator.com/documents (SAFE User Guide PDF, post-money safe)",
       "pg-aord-2015": "https://paulgraham.com/aord.html", "pg-pinch-2014": "https://paulgraham.com/pinch.html",
       "a16z-charts-2026-09": "https://www.a16z.news/p/charts-of-the-week-so-many-apps-so (a16z, 18 September 2026)",
       "pg-fr-2013": "https://paulgraham.com/fr.html",
       "pg-growth-2012": "https://paulgraham.com/growth.html", "pg-ramen-2009": "https://paulgraham.com/ramenprofitable.html",
       "gu-technology-2021": "https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2021/03/Gu-Grace_Technology-and-Disintermediation-in-Online-Marketplaces.pdf",
       "wonderly-pricing": "https://www.wonderly.com/pricing",
       "cursor-spacex-2026": "https://cursor.com/blog/joining-spacex", "cursor-home": "https://cursor.com/",
       "salesforce-fin-2026": "https://www.salesforce.com/news/press-releases/2026/09/10/salesforce-completes-acquisition-of-fin/", "fin-pricing": "https://fin.ai/pricing",
       "uscop-ai-part2-2025": "https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf (29 January 2025)",
       "thaler-2025": "https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf (D.C. Cir., decided 18 March 2025)",
       "yc-faq": "https://www.ycombinator.com/faq", "irs-corporations": "https://www.irs.gov/businesses/small-businesses-self-employed/corporations",
       "irs-llc": "https://www.irs.gov/businesses/small-businesses-self-employed/limited-liability-company-llc",
       "irs-i5472-2024": "https://www.irs.gov/pub/irs-pdf/i5472.pdf (Instructions for Form 5472, Rev. December 2024)",
       "de-annual-report": "https://corp.delaware.gov/frtax/", "de-franchise-methods": "https://corp.delaware.gov/frtaxcalc/",
       "wsgr-q1-2026": "https://www.wsgr.com/a/web/53Cr6jTCinxG7PhbSHKt4H/entrepreneurs-report-q1-2026.pdf (Wilson Sonsini, Q1 2026)",
       "anthropic-agents": "https://www.anthropic.com/engineering/building-effective-agents"}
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
            print()
    elif cmd == "page" and args:
        src = args[0]
        if src == "sicp-unused":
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
