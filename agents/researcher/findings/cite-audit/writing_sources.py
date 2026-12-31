#!/usr/bin/env python3
"""Rebuild writing-brain/sources/<key>.txt from the downloads, in one command (run with python3 -I).

Web pages go through page2text.py (emphasis kept, AI summary panels dropped); PDFs through pdftotext -layout;
Project Gutenberg's _italics_ become *italics*; Markdown is copied. A hand transcription in writing-brain/transcriptions/
<key>.txt (passages read off the page images) goes first, then the machine text under its own heading, so the two are
never confused. The downloads and the results stay on this machine."""
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[4]
RAW = ROOT / "agents/researcher/findings/web-sources/writing/raw"
OCR = ROOT / "agents/researcher/findings/web-sources/writing/text2/feynman.txt"     # tesseract, 300 dpi, all 8 pages
OUT, TR = ROOT / "writing-brain/sources", ROOT / "writing-brain/transcriptions"
P2T = pathlib.Path(__file__).with_name("page2text.py")
HTML = {"research-debt": "research-debt", "plain-principles": "plain-principles", "plain-writing": "plain-writing",
        "plain-design": "plain-design", "plain-test": "plain-test", "orwell": "orwell", "mensh-kording": "mensh-kording",
        "einstein": "einstein", "zoom-in": "zoom-in", "diataxis": "diataxis", "diataxis-compass": "diataxis-compass",
        "diataxis-foundations": "diataxis-foundations", "diataxis-tutorials": "diataxis-tutorials",
        "diataxis-how-to": "diataxis-how-to-guides", "diataxis-reference": "diataxis-reference",
        "diataxis-explanation": "diataxis-explanation", "google-words": "google1-words",
        "google-active-voice": "google1-active-voice", "google-short-sentences": "google1-short-sentences",
        "google-paragraphs": "google1-paragraphs", "google-audience": "google1-audience",
        "google-documents": "google1-documents", "google-lists": "google1-lists-and-tables"}
PDF = {"gopen-swan": "gopen-swan", "shannon": "shannon", "knuth": "knuth", "axler": "axler", "turing": "turing"}
MD = {"pl-address-user": "pl-audience-address-the-user", "pl-must": "pl-conversational-use-must-to-indicate-requirements",
      "pl-noun-strings": "pl-words-avoid-noun-strings", "pl-definitions": "pl-words-minimize-definitions",
      "pl-same-terms": "pl-words-use-the-same-terms-consistently", "pl-headings": "pl-organize-effective-headings",
      "pl-main-idea-first": "pl-organize-place-the-main-idea-before-exceptions-and-conditions",
      "pl-svo-close": "pl-concise-keep-the-subject-verb-and-object-close-together",
      "pl-short-sentences": "pl-concise-write-short-sentences"}
def machine(key):
    if key in HTML:
        tmp = OUT / f".{key}.tmp"; subprocess.run([sys.executable, "-I", str(P2T), str(RAW / f"{HTML[key]}.html"), str(tmp)], check=True)
        t = tmp.read_text(); tmp.unlink(); return t, None
    if key in PDF: return subprocess.run(["pdftotext", "-layout", str(RAW / f"{PDF[key]}.pdf"), "-"], check=True, capture_output=True, text=True).stdout, "PDF text layer (pdftotext -layout)"
    if key in MD: return (RAW / f"{MD[key]}.md").read_text(), None
    if key == "darwin":
        t = (RAW / "darwin.txt").read_text(encoding="utf-8")
        return "# Project Gutenberg eBook 1228 (first edition, 1859). Gutenberg's _italics_ shown as *italics*.\n" + re.sub(r"_([^_]{1,80}?)_", r"*\1*", t), None
    if key == "feynman": return OCR.read_text(), "Uncorrected OCR (tesseract, 300 dpi); never quoted"
    if key == "watson-crick": return subprocess.run(["pdftotext", "-layout", str(RAW / "watson-crick.pdf"), "-"], check=True, capture_output=True, text=True).stdout, "Uncorrected OCR (the scan's own text layer); never quoted"
    raise SystemExit(f"no rule for {key}")
keys = sorted(set(HTML) | set(PDF) | set(MD) | {"darwin", "feynman", "watson-crick"})
OUT.mkdir(exist_ok=True)
for key in keys:
    body, label = machine(key)
    tr = TR / f"{key}.txt"
    text = tr.read_text().rstrip() + f"\n\n== {label} ==\n\n" + body if tr.exists() else body
    (OUT / f"{key}.txt").write_text(text)
print(f"rebuilt {len(keys)} sources in {OUT.relative_to(ROOT)}/")
