"""R-003: check every card's evidence quote against its book's text, page by page."""
import re, subprocess, sys, pathlib, collections

B = pathlib.Path.home() / "code/books"
PDF = {
 "ddd": "Domain Driven Design - Eric Evans.pdf",
 "ddia": "Databases/Designing Data Intensive Applications.pdf",
 "cleanarch": "Software Engineering/Clean Architecture - Robert C Martin.pdf",
 "releaseit": "Software Project Management/Release It! Design and Deploy Production-Ready Software.pdf",
 "sre": "Site Reliability Engineering/The Site Reliability Workbook.pdf",
 "bsrs": "Security/Building Secure And Reliable Systems - Heather Adkins, Betsy Beyer, Paul Blankinship.pdf",
 "sdi": "Interviews/System Design Interview - An Insider's Guide, 2E.pdf",
 "goos": "Growing Object Oriented Software Guided by Tests.pdf",
 "pragprog": "Software Engineering/The Pragmatic Programmer - Andrew Hunt.pdf",
 "accelerate": "Software Engineering/The Science Of Lean Software And DevOps, Accelerate - Building And Scaling High Performing Technology Organizations.pdf",
 "mmm": "Software Project Management/The Mythical Man Month - Essays on Software Engineering, Anniversary Edition 2E, Brooks 1974.pdf",
 "microservices": "System Design/Advanced Microservices - A Hands-on Approach to Microservice Infrastructure & Tooling.pdf",
}
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}

def norm(s, drop_f=False):
    for k, v in LIG.items(): s = s.replace(k, v)
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    return s.replace("f", "") if drop_f else s

_cache = {}
def pages(src):
    if src not in _cache:
        t = subprocess.run(["pdftotext", str(B / PDF[src]), "-"], capture_output=True, text=True).stdout
        _cache[src] = t.split("\f")
    return _cache[src]

rows = []
for f in sorted(pathlib.Path("cards").glob("*.md")):
    for block in f.read_text().split("\n### ")[1:]:
        cid = block.split()[0]
        src = cid.split(".")[0]
        ev = re.search(r"^- evidence:(.*)$", block, re.M)
        if not ev: rows.append((cid, "NO-EVIDENCE", "", "")); continue
        quotes = re.findall(r"[\"“](.+?)[\"”]", ev.group(1))
        q = max(quotes, key=len) if quotes else ev.group(1)
        cited = re.findall(r"(pdf )?pp?\. ?(\d+)", ev.group(1)) or \
                re.findall(r"(pdf )?pp?\. ?(\d+)", (re.search(r"^- source:(.*)$", block, re.M) or [None, ""])[1] or "")
        kind = "pdf" if any(k for k, _ in cited) else "printed"
        cited_n = [int(n) for _, n in cited]
        P = pages(src)
        nq = norm(q)
        hit = [i + 1 for i, p in enumerate(P) if nq and nq in norm(p)]
        mode = "exact"
        if not hit:
            # quote may straddle a page break
            hit = [i + 1 for i in range(len(P) - 1) if nq in norm(P[i] + " " + P[i + 1])]
            mode = "straddle" if hit else mode
        if not hit:
            nf = norm(q, True)
            hit = [i + 1 for i, p in enumerate(P) if nf and nf in norm(p, True)]
            mode = "no-f" if hit else "MISSING"
        rows.append((cid, mode, kind, f"cited {cited_n[:3]} found pdf {hit[:3]}"))

c = collections.Counter(r[1] for r in rows)
print("total", len(rows), dict(c))
offsets = collections.defaultdict(list)
for cid, mode, kind, info in rows:
    m = re.search(r"cited \[(\d+).*found pdf \[(\d+)", info)
    if m: offsets[(cid.split(".")[0], kind)].append(int(m.group(2)) - int(m.group(1)))
print("\nfound-pdf minus cited page, per source (should be constant per source for printed, ~0 for pdf):")
for k, v in sorted(offsets.items()): print(" ", k, collections.Counter(v).most_common(4))
print("\nnon-exact:")
for r in rows:
    if r[1] != "exact": print(" ", r)
