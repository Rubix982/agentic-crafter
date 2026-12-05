#!/usr/bin/env python3
"""E-060: round trip (R, three brains) vs plain cut (P) for two companies, judged blind (design-e060.md).
  rt_test.py gen | judge | summary"""
import json, random, re, statistics, subprocess, sys, pathlib
from common import HERE, ROOT, claude, clean
CANDS = sorted(["pump-co", "joy", "method-financial", "webflow", "govdash", "promise", "aiprise", "ashby"])
COS = ["wonderly", random.Random("E-060").choice(CANDS)]
OUT = HERE / "runs" / "rt-test"; OUT.mkdir(parents=True, exist_ok=True)
BRAINS = [ROOT / "system-design-brain", ROOT / "coding-styles-brain", ROOT / "company-brain"]
BEGIN, END = "=== FIRST RELEASE DESIGN ===", "=== END ==="
SPEC = (f"A founding team of two to four engineers starts building this next month. Write the first-release design between the lines {BEGIN} and {END}, "
        "at most 1,500 words with one Mermaid diagram: what gets built, what is bought, what is done by hand and what is deferred (each with its reason), "
        "the decisions kept, grouped by the failure each prevents, and the questions left to the founders. Write your whole answer as text in this reply: "
        "do not create files or run commands to draft it or count words; keep the design near the limit by eye.")
def inputs(s):
    sysdef = (HERE / "runs/system" / f"{s}.md").read_text()
    sysdef = re.split(r"(?mi)^#+\s*appendix", sysdef)[0]
    return f"<company_analysis>\n{(HERE / 'runs/business' / f'{s}.md').read_text()}\n</company_analysis>\n\n<full_system_definition>\n{sysdef}\n</full_system_definition>\n\n"
def indexes():
    return "".join(f"<index brain=\"{b.name}\">\n" + subprocess.run(["python3", str(b / "lookup.py"), "index"], capture_output=True, text=True).stdout + "</index>\n" for b in BRAINS)
R_STEPS = ("Work through these steps before the final design, each written as a handoff of at most 300 words for the next step:\n"
           "F2 coding: consult the coding-styles brain on the modules (boundaries, parsing, errors, effects, tests); hand the company step the build effort, risk and hard-to-undo decisions per capability.\n"
           "F3 company: consult the company brain (what to build first, test demand, what not to build, first customers, team, money, pricing, competition, top risks); give a verdict on what to build, buy, do by hand or drop.\n"
           "B1 company to coding: turn the verdict into constraints and coding directions for the first release.\n"
           "B2 coding to system design: the modules that exist in the first release and what is deferred, as system-design questions.\n"
           "B3 system design: consult the system-design brain's cards and their 'skip when' lines for what to keep and what to defer, then write the final design.\n"
           "The three brains' indexes are below, so do not run index. For each brain run show at most twice, each time with all the card IDs you need, as one plain python3 command with the full path "
           "(system design: {sd}/lookup.py show ID ID ..., coding: {cs}/lookup.py show ..., company: {co}/lookup.py show ...); no cd, loops or variables. "
           "Do not mention the brains or cards inside the final design.\n\n")
def gen():
    skills = OUT / "_three-skills.md"; skills.write_text("\n\n---\n\n".join((b / "SKILL.md").read_text() for b in BRAINS))
    for s in COS:
        for arm in "RP":
            f = OUT / f"{s}-{arm}.json"
            if f.exists(): continue
            if total() > 10: sys.exit("E-060 cost cap reached")
            if arm == "R":
                prompt = inputs(s) + indexes() + "\n" + R_STEPS.format(sd=BRAINS[0], cs=BRAINS[1], co=BRAINS[2]) + SPEC
                extra = ["--tools", "Bash", "--allowedTools", "Bash(python3:*)"] + sum((["--add-dir", str(b)] for b in BRAINS), []) + ["--append-system-prompt-file", str(skills)]
                log = claude(prompt, "claude-opus-5-5", 4.00, extra, timeout=2400)
            else:
                log = claude(inputs(s) + SPEC, "claude-opus-5-5", 1.50, ["--tools", ""], timeout=1200)
            f.write_text(clean(log)); (OUT / f"{s}-{arm}.md").write_text(log.get("result", ""))
            print("gen", s, arm, log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), flush=True)
PREFIXES = sorted({l.split(".")[0] for b in BRAINS for l in subprocess.run(["python3", str(b / "lookup.py"), "index"], capture_output=True, text=True).stdout.splitlines() if "." in l.split(" ")[0]})
def final(s, arm):
    t = (OUT / f"{s}-{arm}.md").read_text()
    m = re.search(re.escape(BEGIN) + r"(.*?)" + re.escape(END), t, re.S)
    body = m.group(1) if m else t
    body = re.sub(r"\b(?:" + "|".join(map(re.escape, PREFIXES)) + r")\.[a-z][a-z0-9-]+\b", "", body)
    return re.sub(r"\s*\[(?:changed|added)\]", "", body).strip(), bool(m)
JUDGE = ("You are advising a founding team of two to four engineers who will start building the product below next month. First the company (what it sells and how it earns), "
         "then two first-release designs, X and Y, written for this team.\n\n{analysis}\n\n<design_X>\n{x}\n</design_X>\n\n<design_Y>\n{y}\n</design_Y>\n\n"
         "Which design is more useful to hand this team? Consider whether what gets built first addresses what is most uncertain or most costly to get wrong; whether it keeps the decisions that prevent "
         "serious failures (money, security, legal); whether it is concrete enough to start from; and whether it leaves out what is not needed yet. Score each from 1 to 10 and pick the better one. "
         "Reply with JSON only: {{\"scores\": {{\"X\": 0, \"Y\": 0}}, \"better\": \"X\", \"reason\": \"...\"}}")
def judge():
    for s in COS:
        analysis = f"<company>\n{(HERE / 'runs/business' / f'{s}.md').read_text()}\n</company>"
        (R, rm), (P, pm) = final(s, "R"), final(s, "P")
        for model in ("claude-opus-5-5", "claude-sonnet-5-5"):
            for k, order in enumerate((("R", "P"), ("P", "R")), 1):
                f = OUT / f"judge-{s}-{model}-{k}.json"
                if f.exists(): continue
                if total() > 10: sys.exit("E-060 cost cap reached")
                texts = {"R": R, "P": P}; labels = {"X": order[0], "Y": order[1]}
                log = claude(JUDGE.format(analysis=analysis, x=texts[order[0]], y=texts[order[1]]), model, 0.40, ["--tools", ""], timeout=900)
                mm = re.search(r"\{.*\}", log.get("result", ""), re.S)
                try: v = json.loads(mm.group(0)) if mm else None
                except json.JSONDecodeError: v = None
                f.write_text(clean({"company": s, "model": model, "rep": k, "labels": labels, "verdict": v, "markers_found": {"R": rm, "P": pm},
                                    "words": {"R": len(R.split()), "P": len(P.split())}, "total_cost_usd": log.get("total_cost_usd")}))
                print("judge", s, model, k, "ok" if v else "UNPARSED", log.get("total_cost_usd"), flush=True)
def total():
    return sum((json.loads(f.read_text()).get("total_cost_usd") or 0) for f in OUT.glob("*.json"))
def summary():
    # scores keep only X and Y: two Sonnet replies nested "better" inside scores
    d, wins, rows = [], 0, []
    for f in sorted(OUT.glob("judge-*.json")):
        j = json.loads(f.read_text()); v = j["verdict"]
        if not v: continue
        sc = {j["labels"][k]: s for k, s in v["scores"].items() if k in ("X", "Y")}; d.append(sc["R"] - sc["P"]); wins += j["labels"][v["better"]] == "R"
        rows.append(f"{j['company']:10} {j['model']:18} {j['rep']}  R {sc['R']}  P {sc['P']}  better {j['labels'][v['better']]}  words R {j['words']['R']} P {j['words']['P']}  | {v['reason'][:150]}")
    print("\n".join(rows)); print(f"R-P mean {statistics.mean(d):+.2f} over {len(d)}; R picked {wins}/{len(d)}; total ${total():.2f}")
if __name__ == "__main__":
    {"gen": gen, "judge": judge, "summary": summary}[sys.argv[1]]()
