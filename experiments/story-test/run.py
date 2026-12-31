#!/usr/bin/env python3
"""E-088 (T-054): plain explanations (A) against plain plus one story instruction (S), judged blind by the user; see design.md.
  run.py answers    the 16 calls, one at a time, stopping before a call once the total passes $1.50
  run.py density    the check that the instruction took: symbols and numbers per 100 words in each arm
  run.py blind      reading.html and blind-key.json (seeds "E-088-<topic>")
  run.py score      read results.json and apply the frozen decision rule"""
import importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("bp", HERE.parent / "blindpair.py"); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
TOPICS = json.loads((HERE.parent / "writing-test" / "topics.json").read_text())
RUNS = HERE / "runs"; BUDGET = 1.50
ASK = ("A reader asked on {site}: \"{title}\"\n\nExplain this to a reader who is comfortable with school algebra but has not studied "
       "the subject. Write about 300 words of plain prose: no headings, no bullet lists, and no sources or notes line. "
       "Reply with the explanation only.")          # E-087's prompt, word for word
STORY = ("\n\nTell it as a short story. Open on why this idea matters and what is puzzling or unknown about it, so the reader has a "
         "question to hold. Then give the clues, the turn where the obvious view fails or the key idea lands, and an end that says "
         "what is now settled and what is not. Use only as many symbols, letters standing for numbers and worked numbers as the story needs.")
ARMS = {"A": lambda t: [ASK.format(**t), "--tools", ""], "S": lambda t: [ASK.format(**t) + STORY, "--tools", ""]}

def answers():
    RUNS.mkdir(exist_ok=True)
    for t in TOPICS:
        for arm, args in ARMS.items(): bp.call(RUNS, t["id"], arm, args(t), 0.40, BUDGET)

def density():
    for arm in ARMS:
        ds = [bp.density(bp.clean((RUNS / f"{t['id']}-{arm}.md").read_text())) for t in TOPICS]
        w = sum(d["words"] for d in ds)
        sym = sum(d["symbols per 100 words"] * d["words"] for d in ds) / w; num = sum(d["numbers per 100 words"] * d["words"] for d in ds) / w
        print(f"{arm}: {w} words; symbols {sym:.1f} and numbers {num:.1f} per 100 words")

def score():
    wins, rereads, n = bp.score(HERE, list(ARMS))
    s = wins["S"]; verdict = "adopt the instruction" if s >= 7 else "drop the instruction" if s <= 1 else "no clear difference at this size"
    out = f"story preferred {s} of {n}, plain {wins['A']}, equal {wins['equal']}; rereads: plain {rereads['A']}, story {rereads['S']}; verdict: {verdict}"
    (HERE / "result.txt").write_text(out + "\n"); print(out)

if __name__ == "__main__":
    {"answers": answers, "density": density, "blind": lambda: bp.blind(HERE, TOPICS, list(ARMS), "E-088"), "score": score}.get(
        sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
