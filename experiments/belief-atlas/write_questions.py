#!/usr/bin/env python3
"""The hand-written part of items.tsv: source names, questions and skip reasons (E-090), applied in one pass.

Kept as a script so the questions are reviewable in one place and items.tsv can be rebuilt from `atlas.py sample`
plus this file. Skip reasons follow design.md's three rules."""
import csv, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ITEMS = HERE / "items.tsv"

USE = {
    "sd01": ("IETF RFC 8725, \"JSON Web Token Best Current Practices\"",
             "What does IETF RFC 8725 (JSON Web Token Best Current Practices) require of JWT libraries regarding which cryptographic algorithms they will accept?"),
    "sd02": ("Robert C. Martin, Clean Architecture, chapter 30 \"The Database Is a Detail\"",
             "In Clean Architecture, chapter 30 (\"The Database Is a Detail\"), what does Robert C. Martin say is the cost of letting the database's row-and-table structure be known throughout the rest of the system?"),
    "sd03": ("Alex Xu, System Design Interview, chapter \"Design a Key-Value Store\"",
             "In Alex Xu's System Design Interview, chapter \"Design a Key-Value Store\", what does the choice of the quorum settings W, R and N trade off?"),
    "sd04": ("15 U.S.C. 8403, the Restore Online Shoppers' Confidence Act",
             "Under the US Restore Online Shoppers' Confidence Act (15 U.S.C. 8403), what must an online seller using a negative-option feature provide regarding recurring charges?"),
    "sd05": ("Michael Nygard, Release It!, chapter 13 \"Availability\"",
             "In Release It!, how does Michael Nygard say it is best to check whether a feature is available?"),
    "sd07": ("Nicole Forsgren, Jez Humble and Gene Kim, Accelerate, chapter 4 \"Technical Practices\"",
             "In Accelerate, how many active branches at a time did the teams that performed well have?"),
    "sd08": ("15 U.S.C. 7704, the CAN-SPAM Act",
             "Under the US CAN-SPAM Act (15 U.S.C. 7704), for how long after a commercial email is sent must its opt-out mechanism remain able to receive requests?"),
    "cs01": ("Robert C. Martin, Clean Code",
             "In Clean Code, what does Robert C. Martin say about formatting style when several developers work on the same code?"),
    "cs02": ("Robert C. Martin, Clean Code",
             "In Clean Code, does Robert C. Martin say the Law of Demeter applies to data structures that have public variables and no behaviour, and why?"),
    "cs03": ("Martin Fowler, Refactoring",
             "In Refactoring, what does Martin Fowler give as the basic rule of thumb for deciding which things in code belong together?"),
    "cs05": ("Robert C. Martin, Clean Code",
             "In Clean Code, what does Robert C. Martin say comments are properly for?"),
    "cs06": ("Alexis King, \"Parse, don't validate\" (2019)",
             "In Alexis King's essay \"Parse, don't validate\", where in a program does she say the burden of proof should be pushed?"),
    "cs07": ("Robert C. Martin, Clean Code",
             "In Clean Code's chapter on boundaries with third-party code, what does Robert C. Martin say about what your code should depend on, and what risk does he name?"),
    "cs08": ("Michael Feathers, Working Effectively with Legacy Code",
             "In Working Effectively with Legacy Code, what does Michael Feathers say about how fast unit tests must run?"),
    "co01": ("Daniel Kahneman, Thinking, Fast and Slow",
             "In Thinking, Fast and Slow, what share of the entrepreneurs Kahneman cites thought their own chance of succeeding was at least seven in ten?"),
    "co02": ("Paul Graham, \"How to Raise Money\" (2013)",
             "In Paul Graham's 2013 essay \"How to Raise Money\", how should founders treat investors until a certain point, and what counts as that point?"),
    "co04": ("Ben Horowitz, The Hard Thing About Hard Things",
             "In The Hard Thing About Hard Things, what does Ben Horowitz say is the best way for a CEO to learn what they want in an executive before hiring one?"),
    "co05": ("Josh Kaufman, The Personal MBA",
             "In The Personal MBA, what does Josh Kaufman name as the universal currencies in every negotiation?"),
    "co06": ("Grace Gu, \"Technology and Disintermediation in Online Marketplaces\" (2021 draft)",
             "In Grace Gu's 2021 paper \"Technology and Disintermediation in Online Marketplaces\", what does the study imply platforms should invest in to reduce disintermediation?"),
    "co07": ("Delaware Division of Corporations, annual report and franchise tax page",
             "According to the Delaware Division of Corporations, what is the minimum annual franchise tax under the Authorized Shares method, and under the assumed-par-value method?"),
    "co09": ("IRS Form 15620, Section 83(b) Election",
             "According to the IRS (Form 15620), what is the deadline for filing a Section 83(b) election?"),
    "dg01": ("Google for Developers, Technical Writing Two, \"Illustrating\"",
             "In Google's Technical Writing Two unit \"Illustrating\", what does it say often works better than a paragraph-long explanation of a picture?"),
    "dg02": ("the C4 model (Simon Brown), FAQ",
             "According to the C4 model's FAQ, how should the description on a relationship line relate to the line's arrow?"),
    "dg03": ("the C4 model (Simon Brown), \"System context diagram\"",
             "According to the C4 model, what should a system context diagram show, and where does your own system go in it?"),
    "dg04": ("Google for Developers, Technical Writing Two, \"Illustrating\"",
             "In Google's Technical Writing Two unit \"Illustrating\", when does it suggest writing a figure's caption?"),
    "dg06": ("the C4 model (Simon Brown), \"Component diagram\"",
             "Does the C4 model recommend drawing a component diagram for every container, and what does it suggest for component diagrams in long-lived documentation?"),
    "dg07": ("the C4 model (Simon Brown), \"Notation\"",
             "According to the C4 model's notation guidance, what should every diagram's title describe?"),
    "dg09": ("Google for Developers, Technical Writing Two, \"Illustrating\"",
             "In Google's Technical Writing Two unit \"Illustrating\", what did the designer of the London Underground map focus on, according to the unit?"),
    "me01": ("Samyam Rajbhandari et al., \"ZeRO: Memory Optimizations Toward Training Trillion Parameter Models\"",
             "In the ZeRO paper (Rajbhandari et al.), how much memory at least does training the 1.5-billion-parameter GPT-2 need with mixed-precision Adam, and how does that compare with the memory for its 16-bit weights alone?"),
    "me02": ("Jie Ren et al., \"ZeRO-Offload: Democratizing Billion-Scale Model Training\"",
             "In the ZeRO-Offload paper, what is offloaded to the CPU and what is kept on the GPU?"),
    "me03": ("Sergey Slotin, Algorithms for Modern Hardware, section on cache associativity",
             "In Sergey Slotin's Algorithms for Modern Hardware, section on cache associativity, roughly how long does a binary search query take over an array of 2^20 elements, compared with an array of 2^20 + 123 elements?"),
    "me04": ("Brendan Gregg, \"The USE Method: Linux Performance Checklist\"",
             "According to Brendan Gregg's USE method for Linux, how can memory saturation show up even when the traditional Unix page scanner is idle?"),
    "me05": ("Brendan Gregg, \"Memory Leak (and Growth) Flame Graphs\"",
             "In Brendan Gregg's \"Memory Leak (and Growth) Flame Graphs\", what can happen to performance in some applications as memory grows, and why?"),
    "me06": ("Anthropic, \"Effective context engineering for AI agents\"",
             "In Anthropic's engineering post \"Effective context engineering for AI agents\", what does good context engineering mean?"),
    "me07": ("Brendan Gregg, \"CPU Utilization is Wrong\"",
             "In Brendan Gregg's post \"CPU Utilization is Wrong\", what instructions-per-cycle (IPC) value does he use to split his rules, and where does he say that value came from?"),
    "wr01": ("George Gopen and Judith Swan, \"The Science of Scientific Writing\" (1990)",
             "In Gopen and Swan's \"The Science of Scientific Writing\", how do readers treat anything long that comes between a sentence's subject and its verb?"),
    "wr02": ("James Watson and Francis Crick, \"Molecular Structure of Nucleic Acids\" (Nature, 1953)",
             "In their 1953 Nature paper on the structure of DNA, what did Watson and Crick say, in one understated sentence, that the specific base pairing suggests?"),
    "wr04": ("Charles Darwin, On the Origin of Species (1859), Introduction",
             "In the Introduction to On the Origin of Species, how does Darwin state, in a single sentence, the chain of reasoning that leads to natural selection?"),
    "wr05": ("Brett Mensh and Konrad Kording, \"Ten simple rules for structuring papers\" (2017)",
             "What is Rule 1 of Mensh and Kording's \"Ten simple rules for structuring papers\"?"),
    "wr06": ("Alan Turing, \"Computing Machinery and Intelligence\" (1950)",
             "In \"Computing Machinery and Intelligence\", what numerical prediction did Turing make about how well computers would play the imitation game (the interrogator's chance and the length of questioning)?"),
    "wr08": ("Brett Mensh and Konrad Kording, \"Ten simple rules for structuring papers\" (2017)",
             "What do Mensh and Kording, in \"Ten simple rules for structuring papers\", say about rewriting compared with editing a draft bit by bit?"),
    "wr09": ("Donald Knuth, Tracy Larrabee and Paul Roberts, Mathematical Writing (1989)",
             "In Knuth, Larrabee and Roberts's Mathematical Writing, what does Knuth's list of writing rules advise about stating things, especially definitions?"),
}

SKIP = {
    "sd06": "rule 2: the quote's subject (\"This\") is named only in the card, so the question would have to give the decision away",
    "cs04": "rule 2: one of three debugging questions; a question about it either gives it away or expects the other two, which the passage lacks",
    "co03": "rule 1: a definition (ramen profitable) with no claim about practice",
    "co08": "rule 2: the fragment's subject (which product) is named only in the card",
    "dg05": "rule 3: the same point from the same source as dg02 (C4: a line's label agrees with the arrow's direction)",
    "dg08": "rule 1: a definition (a C4 container) with no claim about practice",
    "wr03": "rule 1: a definition (Diátaxis reference guides)",
    "wr07": "rule 3: the same point from the same source as wr01 (Gopen and Swan on subject-verb separation; this is its example)",
}

with ITEMS.open() as f: rows = list(csv.DictReader(f, delimiter="\t"))
cols = list(rows[0])
for r in rows:
    if r["id"] in USE: r["source"], r["question"] = USE[r["id"]]; r["status"], r["note"] = "use", ""
    elif r["id"] in SKIP: r["status"], r["note"], r["source"], r["question"] = "skip", SKIP[r["id"]], "", ""
with ITEMS.open("w", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(rows)
print(f"{sum(r['status'] == 'use' for r in rows)} in use, {sum(r['status'] == 'skip' for r in rows)} skipped")
