#!/usr/bin/env python3
"""Tests for tools/check.py (run: python3 tools/test_check.py): each content check must catch a fault planted in a copy."""
import importlib.util, pathlib, re, shutil, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
spec = importlib.util.spec_from_file_location("chk", HERE / "check.py"); chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)

def copy():
    d = pathlib.Path(tempfile.mkdtemp(prefix="checktest-"))
    for name in ["README.md", "crafter", *[b.name for b in ROOT.glob("*-brain")]]:
        src = ROOT / name
        if src.is_dir(): shutil.copytree(src, d / name, ignore=shutil.ignore_patterns("sources", "passages", "transcriptions", "__pycache__"))
        else: shutil.copy(src, d / name)
    return d

def edit(path, old, new):
    s = path.read_text(); assert old in s, old[:40]; path.write_text(s.replace(old, new, 1))

def test_clean_copy_passes():
    d = copy()
    for name, fn in chk.CONTENT.items(): assert fn(d) == [], (name, fn(d))

def test_long_description():
    d = copy(); f = d / "writing-brain" / "SKILL.md"
    m = re.search(r"^description: (.+)$", f.read_text(), re.M); edit(f, m.group(1), m.group(1) + " x" * 200)
    assert chk.descriptions(d)

def test_stale_count():
    d = copy(); edit(d / "memory-brain" / "SKILL.md", "Thirty-two cards as of", "Twenty-five cards as of")   # what 8c0b9cc carried
    assert any("memory-brain/SKILL.md says Twenty-five" in m for m, _ in chk.counts(d))
    assert chk.fix_counts(d) and chk.counts(d) == []                     # --fix repairs it
    assert "Thirty-two cards as of" in (d / "memory-brain" / "SKILL.md").read_text()

def test_missing_link():
    d = copy(); edit(d / "writing-brain" / "lookup.py", '"orwell": "https://', '"orwell-gone": "https://')
    assert any("[orwell]" in m for m, _ in chk.links(d))

def test_unparseable_card():
    d = copy(); f = sorted((d / "writing-brain" / "cards").glob("*.md"))[0]
    f.write_text(f.read_text() + "\n### write.who-is-reading\n- ask: a duplicate id\n")
    assert chk.lookups(d) == []      # a duplicate id is one card to the index and to the count, so nothing to report
    edit(d / "README.md", "| [`writing-brain`](writing-brain/) | 23 |", "| [`writing-brain`](writing-brain/) | 24 |")
    assert chk.counts(d)

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"): fn(); print("ok", name)
