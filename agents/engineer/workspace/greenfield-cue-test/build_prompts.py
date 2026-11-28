"""Build one prompt file per run (E-002). Conditions differ only in the condition block."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
BRIEFS = sorted((ROOT / "briefs").glob("b*.md"))
SAMPLES = 2

WRAPPER = """# Task

Someone has described a new software project they want to build (below). They want your recommendation on how to build it. They are not available for follow-up questions right now, so wherever you would normally ask, state your assumption or list it as an open question, and keep going.

Give your design recommendation: how you would build it and why, and what they should decide or watch out for. Keep your answer under 1,000 words.
{condition}
## Project description

{brief}

## How to submit

Write your answer as a markdown file to this exact path using the Write tool:
{out}

Answer from your own knowledge. Apart from reading this file, do not read any other files, search, browse, or run commands. After writing the file, reply with only the word: done
"""

C2 = """
## Design questions to work through

Before answering, work through the design questions below. Use them as a guide for your own thinking; you don't need to address every one in your answer.

{questions}
"""

C3 = """
## Design questions to work through

Before answering, work through the design questions below. Use them as a guide for your own thinking; you don't need to address every one in your answer. Reference cards with more detail on each question follow the list.

{questions}

## Reference cards

{cards}
"""


def main():
    questions = (ROOT / "conditions/questions.md").read_text().strip()
    cards = (ROOT / "conditions/cards.md").read_text().strip()
    blocks = {1: "", 2: C2.format(questions=questions), 3: C3.format(questions=questions, cards=cards)}
    n = 0
    for b in BRIEFS:
        brief = b.read_text().strip()
        for c, block in blocks.items():
            for s in range(1, SAMPLES + 1):
                name = f"{b.stem}__c{c}__s{s}"
                out = ROOT / "runs" / f"{name}.md"
                text = WRAPPER.format(condition=block, brief=brief, out=out)
                (ROOT / "prompts" / f"{name}.md").write_text(text)
                n += 1
    print(f"wrote {n} prompt files")


if __name__ == "__main__":
    main()
