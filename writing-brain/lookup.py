#!/usr/bin/env python3
"""Writing brain: writing for a reader (audience, the point first, sentence order, verbs, one name per thing,
stale phrases, documentation by kind, headings, testing on a reader).

  lookup.py index                one line per card: id | ask
  lookup.py search TEXT...       top cards for a writing question (BM25)
  lookup.py show ID [ID...]      the whole card, plus where each quote was checked
  lookup.py page DOC             a saved source (the [key] after a quote), if it is on this machine
  lookup.py passages             the reference passages: whole paragraphs from the sources, one line each
  lookup.py passage ID [ID...]   a passage's full text, with its source, copy, licence and cards

Sources (web pages and papers) are not shipped; without them, `page` prints the recorded checks from verified.tsv and the URL."""
import math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "sources"
URL = {"gopen-swan": "https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf",
       "research-debt": "https://distill.pub/2017/research-debt/",
       "plain-principles": "https://digital.gov/guides/plain-language/principles",
       "plain-writing": "https://digital.gov/guides/plain-language/writing",
       "plain-design": "https://digital.gov/guides/plain-language/design",
       "plain-test": "https://digital.gov/guides/plain-language/test",
       "pl-address-user": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/audience/address-the-user.md",
       "pl-must": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/conversational/use-must-to-indicate-requirements.md",
       "pl-noun-strings": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/words/avoid-noun-strings.md",
       "pl-definitions": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/words/minimize-definitions.md",
       "pl-same-terms": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/words/use-the-same-terms-consistently.md",
       "pl-headings": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/organize/effective-headings.md",
       "pl-main-idea-first": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/organize/place-the-main-idea-before-exceptions-and-conditions.md",
       "pl-svo-close": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/concise/keep-the-subject-verb-and-object-close-together.md",
       "pl-short-sentences": "https://raw.githubusercontent.com/GSA/plainlanguage.gov/main/_pages/guidelines/concise/write-short-sentences.md",
       "google-words": "https://developers.google.com/tech-writing/one/words",
       "google-active-voice": "https://developers.google.com/tech-writing/one/active-voice",
       "google-short-sentences": "https://developers.google.com/tech-writing/one/short-sentences",
       "google-paragraphs": "https://developers.google.com/tech-writing/one/paragraphs",
       "google-audience": "https://developers.google.com/tech-writing/one/audience",
       "google-documents": "https://developers.google.com/tech-writing/one/documents",
       "google-lists": "https://developers.google.com/tech-writing/one/lists-and-tables",
       "diataxis": "https://diataxis.fr/",
       "diataxis-compass": "https://diataxis.fr/compass/",
       "diataxis-foundations": "https://diataxis.fr/foundations/",
       "diataxis-tutorials": "https://diataxis.fr/tutorials/",
       "diataxis-how-to": "https://diataxis.fr/how-to-guides/",
       "diataxis-reference": "https://diataxis.fr/reference/",
       "diataxis-explanation": "https://diataxis.fr/explanation/",
       "orwell": "https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/",
       "mensh-kording": "https://doi.org/10.1371/journal.pcbi.1005619",
       "darwin": "https://www.gutenberg.org/ebooks/1228",
       "einstein": "https://www.fourmilab.ch/etexts/einstein/specrel/www/",
       "shannon": "https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf",
       "feynman": "https://calteches.library.caltech.edu/1976/1/1960Bottom.pdf",
       "knuth": "https://jmlr.csail.mit.edu/reviewing-papers/knuth_mathematical_writing.pdf",
       "axler": "https://linear.axler.net/LADR4e.pdf",
       "zoom-in": "https://distill.pub/2020/circuits/zoom-in/",
       "turing": "https://doi.org/10.1093/mind/LIX.236.433",
       "watson-crick": "https://doi.org/10.1038/171737a0"}
TEXT = {k: SRC / f"{k}.txt" for k in URL}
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
    return [l.split("\t") for l in f.read_text().splitlines()[3:] if l and not l.startswith("#")] if f.exists() else []

def passage_rows():
    f = HERE / "passages.tsv"
    if not f.exists(): return []
    lines = [l for l in f.read_text().split("\n") if l and not l.startswith("#")]
    cols = lines[0].split("\t"); return [dict(zip(cols, l.split("\t"))) for l in lines[1:]]

def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"): print(__doc__); return
    cmd, args, cs = a[1], a[2:], cards()
    if cmd == "index":
        for cid, b in cs.items(): print(f"{cid} | {field(b, 'ask')[:140]}")
    elif cmd == "search":
        words = [w for w in re.findall(r"[a-z][a-z'-]{2,}", " ".join(args).lower()) if w not in STOP]
        low = {c: b.lower() for c, b in cs.items()}; n = len(low); avg = sum(map(len, low.values())) / n
        df = {w: sum(w in t for t in low.values()) for w in set(words)}
        sc = sorted((-sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * t.count(w) * 2.2 / (t.count(w) + 1.2 * (.25 + .75 * len(t) / avg))
                         for w in words if w in t), c) for c, t in low.items())
        for s, c in [x for x in sc if x[0] < 0][:10]: print(f"{c} | {field(cs[c], 'ask')[:140]}")
    elif cmd == "show":
        rec = record()
        for cid in args:
            b = cs.get(cid)
            if not b: print(f"## {cid}: not found (run: lookup.py index)"); continue
            print(f"## {b.rstrip()}")
            for c, src, cited, res, date in rec:
                if c == cid: print(f"checked: {src} {cited}: quote {res} ({date})")
            ps = [r["id"] for r in passage_rows() if cid in [x.strip() for x in r["cards"].split(",")]]
            if ps: print(f"passages: {', '.join(ps)} (lookup.py passage ID)")
            print()
    elif cmd == "page" and args and args[0] in TEXT:
        if TEXT[args[0]].exists(): print(TEXT[args[0]].read_text()); return
        print(f"--- {args[0]} is not on this machine (sources are not shipped with the skill).\nsource: {URL[args[0]]}")
        for c, s, p, res, date in record():
            if s == args[0]: print(f"{c}: quote {res} (checked {date})")
    elif cmd == "passages":
        for r in passage_rows(): print(f"{r['id']} | {r['source']} | {r['shows']}")
    elif cmd == "passage" and args:
        known = {r["id"]: r for r in passage_rows()}
        for pid in args:
            f = next((d / f"{pid}.txt" for d in (HERE / "passages-public", HERE / "passages") if (d / f"{pid}.txt").exists()), None)
            if f: print(f.read_text())
            elif pid in known: print(f"--- {pid} is not on this machine (passages are not shipped; run passages.py build where the sources are).\nsource: {URL.get(known[pid]['source'], known[pid]['source'])}\n")
            else: print(f"## {pid}: not found (run: lookup.py passages)\n")
    else:
        print(__doc__)

if __name__ == "__main__":
    main(sys.argv)
