#!/usr/bin/env python3
"""Reference passages: whole paragraphs cut by code from the saved sources, so the text cannot drift from them.

  passages.py build     cut every passage in passages.tsv into passages/<id>.txt and write passages.lock.tsv
  passages.py check     rebuild in memory; fail if an anchor is missing or repeated, or any text differs from the lock
  passages.py para KEY WORD...   paragraphs of a source that contain all the words (for choosing anchors)

A passage is found by its first and last words (passages.tsv), each of which must occur exactly once in its source.
Sources are rebuilt into paragraphs first: one per line for text taken from web pages; blank-line paragraphs for
Project Gutenberg; for PDF text layers, breaks at blank lines, at deeper indentation or after a short last line, and a
hyphen at a line end is dropped only if the joined word appears elsewhere in the same source. Lines marked "[p. N]" in a
"Verified passages" section were transcribed from the page images and are used before anything else; OCR is never used.
The sources and passages/ stay on this machine (the repository is public). Passages from public-domain and openly licensed
sources (OPEN below) go to passages-public/ with their licence, link and changes, and are published; passages.tsv and
passages.lock.tsv ship too. `check` fails if anything else appears in passages-public/."""
import hashlib, pathlib, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
SRC, OUT, PUBLIC = HERE / "sources", HERE / "passages", HERE / "passages-public"
MANIFEST, LOCK = HERE / "passages.tsv", HERE / "passages.lock.tsv"
GUTENBERG, PDF = {"darwin"}, {"shannon", "gopen-swan", "knuth", "axler", "turing"}

# Title, copy checked, and licence as each page or file states it (checked 2026-12-31).
SOURCES = {
    "darwin": ("Charles Darwin, On the Origin of Species (1859, first edition)", "Project Gutenberg eBook 1228; Gutenberg's _italics_ shown as *italics*", "public domain"),
    "einstein": ("Albert Einstein, \"On the Electrodynamics of Moving Bodies\" (1905), translated by W. Perrett and G. B. Jeffery (1923)", "English translation by W. Perrett and G. B. Jeffery (1923), fourmilab.ch edition", "public domain, as the fourmilab.ch edition states"),
    "shannon": ("Claude Shannon, \"A Mathematical Theory of Communication\", Bell System Technical Journal (1948)", "1998 re-typeset reprint; mathematics transcribed from the page image", "copyright; kept on this machine"),
    "feynman": ("Richard Feynman, \"There's Plenty of Room at the Bottom\", Engineering and Science (February 1960)", "Caltech's scan; transcribed from the page images", "copyright; kept on this machine"),
    "knuth": ("Donald Knuth, Tracy Larrabee and Paul Roberts, Mathematical Writing (Stanford report, 1987)", "PDF text layer (pdfTeX, 2005)", "copyright; kept on this machine"),
    "axler": ("Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024)", "open-access PDF of 21 December 2026; mathematics transcribed from the page image", "CC BY-NC 4.0, as the book states"),
    "zoom-in": ("Chris Olah, Nick Cammarata, Ludwig Schubert, Gabriel Goh, Michael Petrov and Shan Carter, \"Zoom In: An Introduction to Circuits\", Distill (2020)", "distill.pub web page", "CC BY 4.0, as the page states"),
    "gopen-swan": ("George Gopen and Judith Swan, \"The Science of Scientific Writing\", American Scientist (1990)", "a retyped Word copy (2011) hosted at UC San Diego, not the printed article; italics lost", "copyright; kept on this machine"),
    "orwell": ("George Orwell, \"Politics and the English Language\" (1946)", "The Orwell Foundation's web page", "under copyright in the US; the Foundation reproduces it with the Orwell Estate's permission; kept on this machine"),
    "research-debt": ("Chris Olah and Shan Carter, \"Research Debt\", Distill (2017)", "distill.pub web page", "CC BY 4.0, as the page states"),
    "mensh-kording": ("Brett Mensh and Konrad Kording, \"Ten simple rules for structuring papers\", PLOS Computational Biology (2017)", "journals.plos.org web page", "CC BY, as the article states"),
    "diataxis-tutorials": ("Daniele Procida, Diátaxis, \"Tutorials\"", "diataxis.fr web page", "copyright Daniele Procida, as the page states; kept on this machine"),
    "turing": ("Alan Turing, \"Computing Machinery and Intelligence\", Mind 59 (1950)", "the user's copy: a retyped Word file (TuringTest.doc) with visible typing errors, not the printed article", "copyright; kept on this machine"),
    "watson-crick": ("James Watson and Francis Crick, \"Molecular Structure of Nucleic Acids\", Nature 171, 737-738 (1953)", "the user's scan of the printed pages; transcribed from the page images", "copyright; kept on this machine"),
    "plain-writing": ("US General Services Administration, \"Writing for understanding\", Plain language guide series", "digital.gov web page", "a US federal government page; the page states no licence"),
}

# Sources whose passages may be published (the user agreed on 2026-12-31): licence as the source states it, its link,
# where the text came from, and what was changed. Every other passage stays in passages/, which is not committed.
CC_BY = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")
WEB = "taken as text from the web page; italics and bold marked as `*italics*` and `**bold**`; footnotes moved below the passage and numbered in page order; citation markers and figures left out"
OPEN = {
    "darwin": ("public domain", "", "https://www.gutenberg.org/ebooks/1228", "line breaks of the e-text joined; its `_italics_` shown as `*italics*`"),
    "einstein": ("public domain, as the fourmilab.ch edition states", "", "https://www.fourmilab.ch/etexts/einstein/specrel/www/", WEB),
    "zoom-in": CC_BY + ("https://distill.pub/2020/circuits/zoom-in/", WEB),
    "research-debt": CC_BY + ("https://distill.pub/2017/research-debt/", WEB),
    "mensh-kording": CC_BY + ("https://doi.org/10.1371/journal.pcbi.1005619", WEB),
    "axler": ("CC BY-NC 4.0", "https://creativecommons.org/licenses/by-nc/4.0/", "https://linear.axler.net/LADR4e.pdf",
              "the preface from the PDF's text layer with line breaks and hyphenation joined; result 5.19 and its proof transcribed from the page image, math letters plain"),
}

def norm_ws(s): return re.sub(r"\s+", " ", s).strip()

def pdf_paragraphs(text):
    lines = text.split("\n")
    words = set(re.findall(r"[A-Za-z]+", re.sub(r"-\n\s*", "", text)))          # words as they appear mid-line
    mid = set(re.findall(r"[A-Za-z]+-[A-Za-z]+", text))
    lengths = sorted(len(l.strip()) for l in lines if l.strip()) or [80]
    width = lengths[int(0.9 * (len(lengths) - 1))]                             # a full line of body text
    ind = [len(l) - len(l.lstrip()) if l.strip() else None for l in lines]
    def near(i, step):                                                         # indentation of the nearest non-blank line
        j = i + step
        while 0 <= j < len(lines) and ind[j] is None: j += step
        return ind[j] if 0 <= j < len(lines) else None
    paras, cur, prev, unsure = [], "", "", []
    for i, l in enumerate(lines):
        s = l.strip()
        if not s:
            if cur: paras.append(cur); cur = ""
            prev = ""; continue
        before, after = near(i, -1), near(i, 1)                                # a first-line indent stands out from both
        deeper = (before is None or ind[i] >= before + 3) and (after is None or ind[i] >= after + 3)
        short = prev and len(prev) < 0.75 * width and prev[-1:] in '.?!:”"'
        if cur and (deeper or short):
            paras.append(cur); cur = ""
        if not cur: cur = s
        elif re.search(r"[A-Za-z]-$", cur):
            left, right = re.search(r"([A-Za-z]+)-$", cur).group(1), re.match(r"[A-Za-z]+", s)
            joined = left + (right.group(0) if right else "")
            if right and joined in words and f"{left}-{right.group(0)}" not in mid: cur = cur[:-1] + s
            else:
                if right and f"{left}-{right.group(0)}" not in mid: unsure.append(f"{left}-{right.group(0)}")
                cur = cur + s
        else: cur = cur + " " + s
        prev = s
    if cur: paras.append(cur)
    return [norm_ws(p) for p in paras], unsure

def paragraphs(key):
    """(verified paragraphs with their pages, other paragraphs, hyphens the PDF rules could not settle)."""
    text = (SRC / f"{key}.txt").read_text()
    verified, rest, unsure = [], text, []
    if "== Verified passages ==" in text:
        after = text.split("== Verified passages ==", 1)[1]
        block, _, tail = after.partition("\n== ")            # tail starts with the next section's heading
        heading, _, rest = tail.partition("\n")
        verified = [(m.group(1), m.group(2).strip()) for m in re.finditer(r"^\[p\. (\d+)[^\]]*\] (.+)$", block, re.M)]
        if "OCR" in heading: rest = ""                          # never cut a passage from OCR
    if key in GUTENBERG:
        rest = "\n".join(l for l in rest.split("\n") if not l.startswith("# "))
        other = [norm_ws(re.sub(r"-\n", "-", p).replace("\n", " ")) for p in re.split(r"\n\s*\n", rest) if p.strip()]
    elif key in PDF:
        other, unsure = pdf_paragraphs(rest)
    else:
        other = [norm_ws(l) for l in rest.split("\n") if l.strip() and not l.startswith("# ")]
    return verified, other, unsure

def cut(row):
    pid, key, first, last = row["id"], row["source"], row["first"], row["last"]
    verified, other, unsure = paragraphs(key)
    for kind, paras in (("verified", [p for _, p in verified]), ("text", other)):
        joined = "\n\n".join(paras)
        n = joined.count(first)
        if n > 1: raise SystemExit(f"{pid}: first words occur {n} times in {key}: {first!r}")
        if n == 1:
            a = joined.index(first); b = joined.find(last, a)
            if b < 0: raise SystemExit(f"{pid}: last words not found after the first in {key}: {last!r}")
            body = joined[a:b + len(last)]
            pages = sorted({pg for pg, p in verified if p in body}, key=int) if kind == "verified" else []
            flagged = [h for h in unsure if h in body]
            return body, pages, flagged
    raise SystemExit(f"{pid}: first words not found in {key}: {first!r}")

def in_source(key, body):
    """Is the passage in the saved source, allowing only line breaks, and PDF line-end hyphens kept or dropped?"""
    src = norm_ws(re.sub(r"^\[p\. \d+[^\]]*\] ", "", (SRC / f"{key}.txt").read_text(), flags=re.M))
    b = norm_ws(body)
    return any(b in v for v in (src, re.sub(r"(\w)- (\w)", r"\1-\2", src), re.sub(r"(\w)- (\w)", r"\1\2", src)))

def public_readme():
    """passages-public/README.md, generated from OPEN and SOURCES so it always matches the files."""
    lines = ["# Reference passages that may be published", "",
             "Generated by `writing-brain/passages.py build`; do not edit by hand. These passages are not under this repository's MIT",
             "licence. Each is public domain or under the Creative Commons licence named here and in its own file, which also says",
             "where the text came from and what was changed. The other passages the writing brain uses are under copyright and stay",
             "on the machine that fetched their sources.", "", "| File | Source | Licence | Changes |", "|---|---|---|---|"]
    for r in rows():
        if r["source"] not in OPEN: continue
        name, link, url, changes = OPEN[r["source"]]
        lic = f"[{name}]({link})" if link else name
        lines.append(f"| [{r['id']}.txt]({r['id']}.txt) | [{SOURCES[r['source']][0]}]({url}) | {lic} | {changes} |")
    return "\n".join(lines) + "\n"

def rows():
    lines = [l for l in MANIFEST.read_text().split("\n") if l and not l.startswith("#")]
    cols = lines[0].split("\t")
    return [dict(zip(cols, l.split("\t"))) for l in lines[1:]]

def footnotes(key, body):
    """The source's footnotes that the passage points to with [n], when the source keeps them in a numbered list."""
    text = (SRC / f"{key}.txt").read_text()
    if "== Footnotes" not in text: return ""
    notes = dict(re.findall(r"^\[(\d+)\] (.+)$", text.split("== Footnotes", 1)[1], re.M))
    used = [n for n in dict.fromkeys(re.findall(r"\[(\d+)\]", body)) if n in notes]
    return "".join(f"\n[{n}] {notes[n]}" for n in used) and "\n\nFootnotes (from the same page):" + "".join(f"\n[{n}] {notes[n]}" for n in used)

def render(row):
    body, pages, flagged = cut(row)
    body += footnotes(row["source"], body)
    title, copy, licence = SOURCES[row["source"]]
    digest = hashlib.sha256(body.encode()).hexdigest()
    loc = f"p. {', '.join(pages)} (transcribed from the page image)" if pages else "found in the saved source by its first and last words"
    if row["source"] in OPEN:
        name, link, url, changes = OPEN[row["source"]]
        licence = name + (f" ({link})" if link else "")
        extra = [f"# Link: {url}", f"# Changes: {changes}"]
    else: extra = []
    head = [f"# {row['id']}: {row['shows']}", f"# Source: {title}", *extra[:1], f"# Copy: {copy}", f"# Licence: {licence}",
            *extra[1:], f"# Location: {loc}", f"# Cards: {row['cards']}", f"# Words: {len(body.split())}; SHA-256: {digest}"]
    return "\n".join(head) + "\n\n" + body + "\n", digest, len(body.split()), flagged

def main(a):
    cmd = a[1] if len(a) > 1 else "-h"
    if cmd == "para":
        verified, other, _ = paragraphs(a[2])
        for i, p in enumerate([p for _, p in verified] + other):
            if all(w.lower() in p.lower() for w in a[3:]): print(f"[{i}] {p}\n")
        return
    if cmd not in ("build", "check"): print(__doc__); return
    lock, bad = [], 0
    old = {l.split("\t")[0]: l.split("\t")[3] for l in LOCK.read_text().split("\n")[1:] if l} if LOCK.exists() else {}
    for row in rows():
        text, digest, words, flagged = render(row)
        lock.append(f"{row['id']}\t{row['source']}\t{words}\t{digest}")
        for h in flagged: print(f"{row['id']}: line-end hyphen kept, not settled by the source: {h}")
        home = PUBLIC if row["source"] in OPEN else OUT
        if cmd == "build":
            home.mkdir(exist_ok=True); (home / f"{row['id']}.txt").write_text(text)
            (OUT if home is PUBLIC else PUBLIC).joinpath(f"{row['id']}.txt").unlink(missing_ok=True)
        elif home is PUBLIC and (not (PUBLIC / f"{row['id']}.txt").exists() or (PUBLIC / f"{row['id']}.txt").read_text() != text):
            bad += 1; print(f"{row['id']}: passages-public/{row['id']}.txt is missing or edited by hand; run passages.py build")
        elif old.get(row["id"]) != digest:
            bad += 1; print(f"{row['id']}: differs from passages.lock.tsv")
        body = text.split("\n\n", 1)[1].split("\n\nFootnotes (from the same page):")[0]
        if not in_source(row["source"], body):                     # independent of the paragraph rebuilding
            bad += 1; print(f"{row['id']}: text not found in the saved source as written")
    allowed = {r["id"] for r in rows() if r["source"] in OPEN}           # nothing else may ever be published
    for f in PUBLIC.glob("*.txt") if PUBLIC.exists() else []:
        if f.stem not in allowed: bad += 1; print(f"passages-public/{f.name}: not from an openly licensed source; delete it")
    if cmd == "check" and PUBLIC.exists() and (not (PUBLIC / "README.md").exists() or (PUBLIC / "README.md").read_text() != public_readme()):
        bad += 1; print("passages-public/README.md is missing or out of date; run passages.py build")
    if cmd == "build":
        PUBLIC.mkdir(exist_ok=True); (PUBLIC / "README.md").write_text(public_readme())
        LOCK.write_text("id\tsource\twords\tsha256\n" + "\n".join(lock) + "\n")
        print(f"built {len(lock)} passages: {len(allowed)} into {PUBLIC.name}/ (published), the rest into {OUT.name}/ (this machine only); lock -> {LOCK.name}")
        if bad: sys.exit(1)
    else:
        print(f"checked {len(lock)} passages; differing: {bad}"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(sys.argv)
