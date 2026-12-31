#!/usr/bin/env python3
"""Check a draft for the writing faults that code can find, each finding naming the card that explains the fix.

  check.py FILE...          findings at the level calibration earned (WARN is a fault, NOTE is for review); FILE - reads stdin
  check.py --all FILE...    also run the checks calibration dropped, for experiments

Five checks (E-086): hidden verbs and noun strings (write.action-in-the-verb); passives (write.active-or-passive);
long sentences and semicolon chains (write.one-idea-at-a-time); acronyms used before they are spelled out
(write.one-name-per-thing); stock phrases and pretentious words from Orwell's essay (write.stale-phrases). Each check's
level comes from calibrate.py, which runs it on bad examples the sources label as bad and on the reference passages.
Subject-verb distance (write.subject-near-verb) needs a parser and is not checked. Exit code 1 if any WARN is found."""
import json, pathlib, re, sys

# Each check's level is written by `calibrate.py --write` (E-086); see experiments/writing-check/results.md.
CHECKS = ["hidden-verbs", "passives", "long-sentences", "acronyms", "stock-phrases"]
_levels = pathlib.Path(__file__).with_name("check_levels.json")
LEVELS = {k: json.loads(_levels.read_text()).get(k, "DROP") if _levels.exists() else "DROP" for k in CHECKS}
CARD = {"hidden-verbs": "write.action-in-the-verb", "passives": "write.active-or-passive", "long-sentences": "write.one-idea-at-a-time",
        "acronyms": "write.one-name-per-thing", "stock-phrases": "write.stale-phrases"}

ABBREV = ["e.g.", "i.e.", "et al.", "etc.", "Fig.", "Figs.", "Mr.", "Mrs.", "Dr.", "St.", "vs.", "p.", "pp.", "No.", "cf.", "ch.", "Prof.", "Eq.", "e. g."]

def sentences(text):
    """Split prose into sentences, keeping common abbreviations whole."""
    t = re.sub(r"\s+", " ", text)
    for a in ABBREV: t = t.replace(a, a.replace(".", "\u2024"))
    parts = re.split(r"(?<=[.?!])[\"”’)\]*]*\s+(?=[A-Z“\"(‘'0-9*])", t)
    return [p.replace("\u2024", ".").strip() for p in parts if p.strip()]

def words(s): return re.findall(r"[A-Za-z][A-Za-z'’-]*", s)

# (a) hidden verbs: a light verb, then within three words a noun made from a verb (plain-language guide, Orwell's operators)
LIGHT = r"(?:make|makes|made|making|give|gives|gave|given|giving|conduct|conducts|conducted|conducting|perform|performs|performed|performing|take|takes|took|taken|taking|achieve|achieves|achieved|provide|provides|provided|providing|reach|reaches|reached|undertake|undertakes|undertook|undertaken|carry out|carries out|carried out|(?:is|are|was|were|be|been) responsible for)"
NOMINAL = r"[a-z]+(?:tion|sion|ment|ance|ence|sis)s?"
HIDDEN = re.compile(rf"\b{LIGHT}\b(?:\s+[a-z'’-]+){{0,2}}?\s+({NOMINAL})\b", re.I)
STOP = set("""a an the and or but nor so yet for of to in on at by with from into onto upon over under about above below between among through
during before after since until while as than that this these those which who whom whose what when where why how if then else not no
is are was were be been being am do does did have has had will would shall should can could may might must it its they them their there
he him his she her we us our you your i me my one ones each every all any some such more most other another both either neither""".split())
def noun_strings(s):
    run, out = [], []
    for tok in re.findall(r"[A-Za-z'’-]+|[^\sA-Za-z]", s):
        if re.fullmatch(r"[a-z][a-z'’-]*", tok) and tok not in STOP and not tok.endswith("ly"): run.append(tok)
        else:
            if len(run) >= 5: out.append(" ".join(run))
            run = []
    if len(run) >= 5: out.append(" ".join(run))
    return out

# (b) passives: a form of "be", an optional adverb, a past participle
IRREGULAR = """done made given taken seen known shown written found held kept left built brought thought told sold sent spent paid put
set cut begun broken chosen driven eaten fallen forgotten hidden born borne drawn grown thrown worn torn sworn understood meant led fed
felt lost laid bound caught taught bought fought sought won struck spoken stolen frozen proven shaken forbidden ridden risen withdrawn
undertaken overtaken mistaken overcome dealt dug hung lent lit shot shut slit spun split spread stuck stung swept swung wound""".split()
PASSIVE = re.compile(r"\b(?:am|is|are|was|were|be|been|being)\s+(?:[a-z]+ly\s+)?([a-z]+ed|" + "|".join(IRREGULAR) + r")\b", re.I)

# (d) acronyms: an all-capital word whose first use is not beside its expansion in parentheses
ROMAN = re.compile(r"^(?=[IVX])X{0,3}(IX|IV|V?I{0,3})$")   # chapter-style numerals, I to XXXIX; not CLI, MD or CD

# (e) stock phrases and pretentious words, as Orwell lists them in "Politics and the English Language" (1946)
PHRASES = [r"ring(?:s|ing)? the changes on", r"(?:tak(?:e|es|ing)|took) up the cudgels for", r"toe(?:s|d)? the line", r"(?:rid(?:e|es|ing)|rode) roughshod over",
           r"stand(?:s|ing)? shoulder to shoulder with", r"play(?:s|ed|ing)? into the hands of", r"no axe to grind", r"grist to the mill",
           r"fishing in troubled waters", r"on the order of the day", r"achilles['’] heel", r"swan song", r"hotbed",
           r"render(?:s|ed|ing)? inoperative", r"militat(?:e|es|ed|ing) against", r"prov(?:e|es|ed|ing) unacceptable", r"(?:mak(?:e|es|ing)|made) contact with",
           r"(?:be|is|are|was|were|being) subject to", r"g(?:ive|ives|ave|iven|iving) rise to", r"g(?:ive|ives|ave|iven|iving) grounds for",
           r"ha(?:ve|s|d|ving) the effect of", r"play(?:s|ed|ing)? a leading (?:part|role) in", r"(?:mak(?:e|es|ing)|made) itself felt",
           r"(?:tak(?:e|es|ing)|took) effect", r"exhibit(?:s|ed|ing)? a tendency to", r"serv(?:e|es|ed|ing) the purpose of",
           r"with respect to", r"having regard to", r"the fact that", r"by dint of", r"in view of", r"in the interests? of", r"on the hypothesis that",
           r"greatly to be desired", r"cannot be left out of account", r"a development to be expected in the near future",
           r"deserving of serious consideration", r"brought to a satisfactory conclusion",
           r"cul de sac", r"ancien r[ée]gime", r"deus ex machina", r"mutatis mutandis", r"status quo"]
PRETENTIOUS = """phenomenon phenomena element elements objective categorical effective virtual basic primary promote promotes promoted
constitute constitutes constituted exhibit exhibits exhibited exploit exploits exploited utilize utilizes utilized utilise utilises utilised
eliminate eliminates eliminated liquidate epoch-making epic historic unforgettable triumphant age-old inevitable inexorable veritable
expedite ameliorate predict extraneous deracinated clandestine sub-aqueous""".split()
STOCK = re.compile(r"\b(?:" + "|".join(f"(?:{p})" for p in PHRASES) + r"|" + "|".join(map(re.escape, PRETENTIOUS)) + r")\b", re.I)

def findings(text, run=None):
    """Yield (check, sentence number, message, excerpt) for a text."""
    run = run or [k for k, v in LEVELS.items() if v != "DROP"]
    seen_acr = set()
    for n, s in enumerate(sentences(text), 1):
        if "hidden-verbs" in run:
            for m in HIDDEN.finditer(s): yield "hidden-verbs", n, "a verb hidden in a noun; use the verb", m.group(0)
            for ns in noun_strings(s): yield "hidden-verbs", n, "a string of five or more nouns and modifiers; open it up", ns
        if "passives" in run:
            for m in PASSIVE.finditer(s): yield "passives", n, "passive; keep it only if the paragraph is about the thing acted on", m.group(0)
        if "long-sentences" in run:
            w = len(words(s))
            if w > 40: yield "long-sentences", n, f"{w} words; one idea per sentence", s[:80] + "..."
            if s.count(";") >= 2: yield "long-sentences", n, f"{s.count(';')} semicolons in one sentence", s[:80] + "..."
        if "acronyms" in run:
            for m in re.finditer(r"\b[A-Z]{2,6}s?\b", s):
                a = m.group(0).rstrip("s") if m.group(0).endswith("s") and m.group(0)[:-1].isupper() else m.group(0)
                if a in seen_acr or ROMAN.match(a): continue
                seen_acr.add(a)
                before, after = s[:m.start()], s[m.end():]
                if before.rstrip().endswith("(") or after.lstrip().startswith("("): continue
                yield "acronyms", n, "acronym used before it is spelled out", a
        if "stock-phrases" in run:
            for m in STOCK.finditer(s): yield "stock-phrases", n, "stock phrase or pretentious word (Orwell's list); say it plainly", m.group(0)

def prose(path):
    """The prose of a file: skips '#' header and heading lines, fenced code and table rules."""
    out, fence = [], False
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    for line in raw.split("\n"):
        if line.strip().startswith("```"): fence = not fence; continue
        if fence or line.startswith("#") or re.fullmatch(r"[\s|:-]*", line): continue
        out.append(line)
    return "\n".join(out)

def main(a):
    files = [x for x in a[1:] if not x.startswith("--")]  # "-" means stdin
    if not files: print(__doc__); return
    run = list(CHECKS) if "--all" in a else None
    warned = 0
    for f in files:
        for check, n, msg, ex in findings(prose(f), run):
            level = LEVELS[check]; warned += level == "WARN"
            print(f"{f}: sentence {n}: {level} [{CARD[check]}] {msg}: «{ex}»")
    sys.exit(1 if warned else 0)

if __name__ == "__main__":
    main(sys.argv)
