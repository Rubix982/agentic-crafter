#!/usr/bin/env python3
"""One check for every brain (E-089). Each failure says what to fix.

  python3 tools/check.py              every check
  python3 tools/check.py --hook       the content checks, plus the audits and tests of the brains the staged files touch
  python3 tools/check.py --fix        rewrite every stated card count (brain SKILL.md, README table, crafter) to the real count
  python3 tools/check.py --install    make that the git pre-commit hook (skip it once with: git commit --no-verify)
  python3 tools/check.py --replay     the content checks on every past commit that touched a SKILL.md, cards, README or lookup.py

Content checks need nothing outside the repository: SKILL.md descriptions at most 1,400 characters; the card counts that a
brain's SKILL.md, the README's skill table and crafter's SKILL.md state equal the cards there are; every lookup.py lists its
cards; every source a card cites has a link in its brain's lookup.py. The quote audits, the coding examples and the writing
brain's passages and tests run where their sources are on this machine, and are skipped, not failed, where they are not."""
import pathlib, re, subprocess, sys, tarfile, tempfile, io
ROOT = pathlib.Path(__file__).resolve().parents[1]
AUDITS = ROOT / "agents/researcher/findings/cite-audit"
UNITS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}

def number(w):
    w = w.lower()
    if w.isdigit(): return int(w)
    if w in UNITS: return UNITS.index(w)
    parts = w.split("-")
    if parts[0] in TENS: return TENS[parts[0]] + (UNITS.index(parts[1]) if len(parts) > 1 and parts[1] in UNITS else 0)
    return None

def brains(root):
    return sorted(p.name for p in root.glob("*-brain") if (p / "lookup.py").exists() and (p / "cards").is_dir())

def cards(root, brain):
    ids = []
    for f in sorted((root / brain / "cards").glob("*.md")):
        ids += [b.split("\n", 1)[0].strip() for b in re.split(r"\n### ", f.read_text())[1:]]
    return ids

# ---- content checks: each returns a list of (message, fix) ----

def descriptions(root):
    out = []
    for f in sorted(root.glob("*/SKILL.md")):
        m = re.search(r"^description: (.+)$", f.read_text(), re.M)
        if m and len(m.group(1)) > 1400:
            out.append((f"{f.parent.name}/SKILL.md description is {len(m.group(1))} characters", f"shorten it to 1,400 or fewer"))
    return out

CRAFTER_NAMES = {"system design": "system-design-brain", "coding styles": "coding-styles-brain", "company": "company-brain",
                 "diagrams": "diagrams-brain", "memory and speed": "memory-brain", "writing for a reader": "writing-brain"}

def counts(root):
    out, actual = [], {b: len(set(cards(root, b))) for b in brains(root)}
    for b, n in actual.items():
        f = root / b / "SKILL.md"
        if not f.exists(): continue
        m = re.search(r"\b(\d+|[A-Za-z]+(?:-[a-z]+)?) cards as of \d{4}-\d{2}-\d{2}(.{0,80})|\((\d+) as of \d{4}-\d{2}-\d{2}(.{0,80})", f.read_text())
        if m:
            stated, tail = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
            if "wc -l" not in tail and number(stated) is not None and number(stated) != n:
                out.append((f"{b}/SKILL.md says {stated} cards; there are {n}", "run python3 tools/check.py --fix"))
    readme = root / "README.md"
    if readme.exists():
        for m in re.finditer(r"^\| \[`([a-z-]+-brain)`\]\([^)]*\) \| (\d+) \|", readme.read_text(), re.M):
            if m.group(1) in actual and int(m.group(2)) != actual[m.group(1)]:
                out.append((f"README's table says {m.group(1)} has {m.group(2)} cards; there are {actual[m.group(1)]}", "run python3 tools/check.py --fix"))
    crafter = root / "crafter" / "SKILL.md"
    if crafter.exists():
        t = crafter.read_text()
        for name, b in CRAFTER_NAMES.items():
            m = re.search(rf"\b{name} \((\d+)", t)
            if m and b in actual and int(m.group(1)) != actual[b]:
                out.append((f"crafter/SKILL.md says {name} has {m.group(1)} cards; there are {actual[b]}", "run python3 tools/check.py --fix"))
        m = re.search(r"\b([A-Z][a-z]+) brains as of", t)
        if m and number(m.group(1)) is not None and number(m.group(1)) != len(actual):
            out.append((f"crafter/SKILL.md says {m.group(1)} brains; there are {len(actual)}", "run python3 tools/check.py --fix"))
    return out

def lookups(root):
    out = []
    for b in brains(root):
        r = subprocess.run([sys.executable, str(root / b / "lookup.py"), "index"], capture_output=True, text=True, timeout=120, cwd=root)
        lines = [l for l in r.stdout.splitlines() if " | " in l]
        n = len(set(cards(root, b)))
        if r.returncode != 0: out.append((f"{b}/lookup.py index failed: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode}", f"fix {b}/lookup.py"))
        elif len(lines) != n: out.append((f"{b}/lookup.py index lists {len(lines)} cards; the cards hold {n}", f"look for a card {b}/lookup.py cannot parse"))
    if (root / "crafter" / "lookup.py").exists():
        r = subprocess.run([sys.executable, str(root / "crafter" / "lookup.py"), "search", "memory"], capture_output=True, text=True, timeout=120, cwd=root)
        if r.returncode != 0: out.append(("crafter/lookup.py search failed", "fix crafter/lookup.py"))
    return out

def links(root):
    out = []
    for b in brains(root):
        lk = (root / b / "lookup.py").read_text()
        if "URL = {" not in lk: continue
        urls = set(re.findall(r'"([a-z0-9-]+)": "https?://', lk))
        cited = set()
        for f in (root / b / "cards").glob("*.md"):
            cited |= set(re.findall(r'^\s*- ".+" \[([a-z0-9-]+)\]\s*$', f.read_text(), re.M))
        for k in sorted(cited - urls):
            out.append((f"{b}: [{k}] is cited but has no link in lookup.py", f"add \"{k}\" to URL in {b}/lookup.py"))
    return out

def words(n, like):
    """n written the way the old count was: digits, or a capitalised word up to ninety-nine."""
    if like.isdigit() or n >= 100: return str(n)
    w = UNITS[n] if n < 20 else [k for k, v in TENS.items() if v == n // 10 * 10][0] + (f"-{UNITS[n % 10]}" if n % 10 else "")
    return w.capitalize() if like[:1].isupper() else w

def fix_counts(root=ROOT):
    """Rewrite each stated card count to the real one; returns the files changed."""
    import datetime
    today, changed = datetime.date.today().isoformat(), []
    actual = {b: len(set(cards(root, b))) for b in brains(root)}
    def rewrite(path, fn):
        t = path.read_text(); u = fn(t)
        if u != t: path.write_text(u); changed.append(str(path.relative_to(root)))
    for b, n in actual.items():
        def skill(t, n=n):
            m = re.search(r"\b(\d+|[A-Za-z]+(?:-[a-z]+)?) cards as of \d{4}-\d{2}-\d{2}(.{0,80})", t)
            if not m or "wc -l" in m.group(2) or number(m.group(1)) in (None, n): return t
            return t[:m.start()] + f"{words(n, m.group(1))} cards as of {today}" + t[m.start() + len(m.group(0)) - len(m.group(2)):]
        if (root / b / "SKILL.md").exists(): rewrite(root / b / "SKILL.md", skill)
    rewrite(root / "README.md", lambda t: re.sub(r"^(\| \[`([a-z-]+-brain)`\]\([^)]*\) \| )(\d+)( \|)",
            lambda m: m.group(1) + str(actual.get(m.group(2), int(m.group(3)))) + m.group(4), t, flags=re.M))
    def crafter(t):
        for name, b in CRAFTER_NAMES.items():
            if b in actual: t = re.sub(rf"\b({name} \()(\d+)", lambda m: m.group(1) + str(actual[b]), t)
        return re.sub(r"\b([A-Z][a-z]+) brains as of \d{4}-\d{2}-\d{2}", lambda m: f"{words(len(actual), m.group(1))} brains as of {today}"
                      if number(m.group(1)) != len(actual) else m.group(0), t)
    if (root / "crafter" / "SKILL.md").exists(): rewrite(root / "crafter" / "SKILL.md", crafter)
    return changed

CONTENT = {"descriptions": descriptions, "counts": counts, "lookups": lookups, "links": links}

# ---- checks that need the sources on this machine ----

def heavy(only=None):
    """(name, command, the path that must exist, the brain it belongs to)."""
    books = pathlib.Path.home() / "code" / "books"
    cache = AUDITS / ".textcache"
    rows = [("system-design quotes", [str(AUDITS / "audit.py"), str(cache)], books, "system-design-brain"),
            ("coding quotes", [str(AUDITS / "style_audit.py")], books, "coding-styles-brain"),
            ("company quotes", [str(AUDITS / "company_audit.py")], books, "company-brain"),
            ("diagrams quotes", [str(AUDITS / "diagrams_audit.py")], ROOT / "diagrams-brain" / "sources", "diagrams-brain"),
            ("memory quotes", [str(AUDITS / "memory_audit.py")], ROOT / "agents/researcher/findings/web-sources/memory/text", "memory-brain"),
            ("writing quotes", [str(AUDITS / "writing_audit.py")], ROOT / "writing-brain" / "sources", "writing-brain"),
            ("coding examples", [str(ROOT / "coding-styles-brain/examples/check.py")], ROOT, "coding-styles-brain"),
            ("writing passages", [str(ROOT / "writing-brain/passages.py"), "check"], ROOT / "writing-brain" / "sources", "writing-brain"),
            ("writing check tests", [str(ROOT / "writing-brain/test_check.py")], ROOT, "writing-brain")]
    return [r for r in rows if only is None or r[3] in only]

def run(only_heavy=None, root=ROOT, quiet=False):
    failed = 0
    for name, fn in CONTENT.items():
        problems = fn(root)
        for msg, fix in problems: print(f"FAIL [{name}] {msg}; fix: {fix}")
        if not problems and not quiet: print(f"ok   [{name}]")
        failed += len(problems)
    for name, cmd, need, _ in heavy(only_heavy):
        if not need.exists(): print(f"skip [{name}] its sources are not on this machine"); continue
        r = subprocess.run([sys.executable, *cmd], capture_output=True, text=True, timeout=900, cwd=ROOT)
        if r.returncode == 0: print(f"ok   [{name}]")
        else:
            failed += 1; tail = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()][-3:]
            print(f"FAIL [{name}] {' / '.join(tail)}; fix: run python3 {' '.join(pathlib.Path(c).name if c.startswith(str(ROOT)) else c for c in cmd)} and read its output")
    return failed

def staged_brains():
    names = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True, cwd=ROOT).stdout.split()
    touched = {n.split("/")[0] for n in names}
    if any(n.startswith("agents/researcher/findings/cite-audit/") for n in names): touched |= set(brains(ROOT))
    return touched

def replay():
    paths = ["*/SKILL.md", "*/cards/*", "README.md", "*/lookup.py", "crafter/*"]
    commits = subprocess.run(["git", "log", "--reverse", "--format=%h %s", "--", *paths], capture_output=True, text=True, cwd=ROOT).stdout.splitlines()
    bad = 0
    for line in commits:
        h = line.split()[0]
        with tempfile.TemporaryDirectory(prefix="replay-") as d:
            data = subprocess.run(["git", "archive", h], capture_output=True, cwd=ROOT).stdout
            tarfile.open(fileobj=io.BytesIO(data)).extractall(d, filter="data")
            problems = [(n, m) for n, fn in CONTENT.items() for m, _ in fn(pathlib.Path(d))]
        if problems:
            bad += 1; print(f"{line[:90]}")
            for n, m in problems: print(f"    [{n}] {m}")
    print(f"{len(commits)} commits replayed; {bad} would have been stopped")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--install" in a:
        hook = ROOT / ".git" / "hooks" / "pre-commit"
        hook.write_text("#!/bin/sh\n# Installed by tools/check.py --install (E-089). Skip once with: git commit --no-verify\nexec python3 tools/check.py --hook\n")
        hook.chmod(0o755); print("installed", hook.relative_to(ROOT))
    elif "--replay" in a: replay()
    elif "--fix" in a: print("\n".join(fix_counts()) or "nothing to fix")
    elif "--hook" in a: sys.exit(1 if run(staged_brains(), quiet=True) else 0)
    else: sys.exit(1 if run() else 0)
