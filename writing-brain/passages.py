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
The sources and passages/ stay on this machine (the repository is public); passages.tsv and passages.lock.tsv ship."""
import hashlib, pathlib, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
SRC, OUT = HERE / "sources", HERE / "passages"
MANIFEST, LOCK = HERE / "passages.tsv", HERE / "passages.lock.tsv"
GUTENBERG, PDF = {"darwin"}, {"shannon", "gopen-swan", "knuth", "axler"}

# Title, copy checked, and licence as each page or file states it (checked 2026-12-31).
SOURCES = {
    "darwin": ("Charles Darwin, On the Origin of Species (1859, first edition)", "Project Gutenberg eBook 1228; Gutenberg's _italics_ shown as *italics*", "public domain"),
    "einstein": ("Albert Einstein, \"On the Electrodynamics of Moving Bodies\" (1905)", "English translation by W. Perrett and G. B. Jeffery (1923), fourmilab.ch edition", "public domain, as the fourmilab.ch edition states"),
    "shannon": ("Claude Shannon, \"A Mathematical Theory of Communication\", Bell System Technical Journal (1948)", "1998 re-typeset reprint; mathematics transcribed from the page image", "copyright; kept on this machine"),
    "feynman": ("Richard Feynman, \"There's Plenty of Room at the Bottom\", Engineering and Science (February 1960)", "Caltech's scan; transcribed from the page images", "copyright; kept on this machine"),
    "knuth": ("Donald Knuth, Tracy Larrabee and Paul Roberts, Mathematical Writing (Stanford report, 1987)", "PDF text layer (pdfTeX, 2005)", "copyright; kept on this machine"),
    "axler": ("Sheldon Axler, Linear Algebra Done Right, 4th ed. (2024)", "open-access PDF of 21 December 2026; mathematics transcribed from the page image", "CC BY-NC 4.0, as the book states"),
    "zoom-in": ("Chris Olah et al., \"Zoom In: An Introduction to Circuits\", Distill (2020)", "distill.pub web page", "CC BY 4.0, as the page states"),
    "gopen-swan": ("George Gopen and Judith Swan, \"The Science of Scientific Writing\", American Scientist (1990)", "a retyped Word copy (2011) hosted at UC San Diego, not the printed article; italics lost", "copyright; kept on this machine"),
    "orwell": ("George Orwell, \"Politics and the English Language\" (1946)", "The Orwell Foundation's web page", "under copyright in the US; the Foundation reproduces it with the Orwell Estate's permission; kept on this machine"),
    "research-debt": ("Chris Olah and Shan Carter, \"Research Debt\", Distill (2017)", "distill.pub web page", "CC BY 4.0, as the page states"),
    "mensh-kording": ("Brett Mensh and Konrad Kording, \"Ten simple rules for structuring papers\", PLOS Computational Biology (2017)", "journals.plos.org web page", "CC BY, as the article states"),
    "diataxis-tutorials": ("Daniele Procida, Diátaxis, \"Tutorials\"", "diataxis.fr web page", "copyright Daniele Procida, as the page states; kept on this machine"),
    "plain-writing": ("US General Services Administration, \"Writing for understanding\", Plain language guide series", "digital.gov web page", "a US federal government page; the page states no licence"),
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
    head = [f"# {row['id']}: {row['shows']}", f"# Source: {title}", f"# Copy: {copy}", f"# Licence: {licence}",
            f"# Location: {loc}", f"# Cards: {row['cards']}", f"# Words: {len(body.split())}; SHA-256: {digest}"]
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
        if cmd == "build":
            OUT.mkdir(exist_ok=True); (OUT / f"{row['id']}.txt").write_text(text)
        elif old.get(row["id"]) != digest:
            bad += 1; print(f"{row['id']}: differs from passages.lock.tsv")
        body = text.split("\n\n", 1)[1].split("\n\nFootnotes (from the same page):")[0]
        if not in_source(row["source"], body):                     # independent of the paragraph rebuilding
            bad += 1; print(f"{row['id']}: text not found in the saved source as written")
    if cmd == "build":
        LOCK.write_text("id\tsource\twords\tsha256\n" + "\n".join(lock) + "\n")
        print(f"built {len(lock)} passages into {OUT.name}/; lock -> {LOCK.name}")
    else:
        print(f"checked {len(lock)} passages; differing: {bad}"); sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(sys.argv)
