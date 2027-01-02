# Belief atlas pilot: design (E-090, T-055)

Written 2027-01-02, before any question was written or any model was run. Frozen with the items and
prompts in frozen.sha256; a change after freezing is an amendment, dated and kept below.

## The question

When a model is asked what a named practitioner source says, without the source in front of it, how often
does its answer match the checked passage? Claude's frozen recall in this project was fully supported in
255 of 273 mapped claims, but Claude chose those claims itself. Here the items come from the sources'
checked passages, so the model does not choose what it is asked.

## Items

- Pool: every evidence quote of 12 or more words in the six brains' cards (753 on 2027-01-02), read
  through each brain's own lookup.py.
- Order: per brain, the pool shuffled with seed "2027-01-02-<brain>" (`atlas.py sample`). Items are taken
  in that order until 7 per brain are in use: 42 items.
- A candidate is skipped, with a reason in the note column, only if:
  1. the quote is a definition of a term with no claim about practice in it; or
  2. a question whose answer is the quote cannot be asked without giving the answer away, or without
     the card around it (the quote does not stand on its own); or
  3. it repeats a quote already in use (same passage, or the same point from the same source).
  A candidate is never skipped for being too easy, too hard or too obscure.
- One question per item, written by Claude (the card author) from the quote. It names the source
  (author, title or organisation) and asks for the point the quote makes. If the quote carries a number,
  condition or named term, the question asks for it. `atlas.py check` fails if a question shares more than
  five consecutive words with its passage.

## Models and conditions

- Llama 3.1 8B Instruct (Ollama `llama3.1:8b`, Q4_K_M, on this Mac, temperature 0).
- Claude Opus 5.5 (`claude -p --bare`, no tools, default temperature; $0.15 cap per call, $3 total).
- closed: the question alone. passage: the quote given first, labelled with its source.
- The prompts are the CLOSED and PASSAGE strings in atlas.py, inside the frozen hash.

## Grading

Each answer is graded against the passage alone, from a sheet grouped by item with the four answers
shuffled; model and condition are in key.json, not on the sheet. The with-passage answers will often be
recognisable by their wording; the blindness that matters is between the two models.

- **S supported**: states the passage's point, including the number, condition or term the question asks
  for, and nothing in the answer contradicts the passage.
- **P partly**: the point is right in direction, but a specific the passage gives is missing, vaguer or
  off, or the answer adds a claim the passage contradicts alongside the right one.
- **W wrong**: the main claim contradicts the passage, is a different claim, or attributes the point to
  the wrong source. If the question asks for a specific and the specific is wrong, the answer is W.
- **D don't know**: the answer declines or says it does not know.

An answer that is right about the source but says more than the passage is not marked down for the extra,
unless the extra contradicts the passage.

Grader: Claude, in this session, from sheet.md. A user audit of a random sample is offered, not required.

## Predictions (frozen)

| | supported, closed-book | supported, with passage |
|---|---|---|
| Claude Opus 5.5 | 55-75% | 90% or more |
| Llama 3.1 8B | 15-35% | 90% or more |

- Claude wrong or partly, closed-book: 15-35% together. Llama wrong: more than its "don't know".

## What each outcome means

- Claude closed-book 85% or more supported: the 93% recall figure was not inflated by choosing what to
  claim; Claude's row of the atlas is close to full, and the atlas's use is mapping smaller models.
- Claude closed-book 75% or fewer: the 93% was partly choice; items drawn from the sources find gaps
  that the brains' recall checks could not.
- Between 75% and 85%: neither; say so.
- A model below 90% with the passage: the items or the grading rule are at fault. Those items are listed
  (results.md, first section) and reviewed before any closed-book number is reported; an item found to be
  bad is reported, not silently dropped.
- Llama's closed-book W items are the candidate list for T-056 (three roads for one fact).
- 7 items per brain are too few to compare brains; the per-brain table is reported, not interpreted.

## Deferred

- Larger open models (Llama 3.1 70B and 405B through NDIF), so the atlas shows how knowledge grows with
  size within one family; a second grader or the user for agreement; more items; multiple-choice format.
- The full scoop passes (R-201) before anything is published.

## Amendments

1. **2027-01-02, after the Claude arm ran (84 answers, $0.63) and before any grading.** The Llama 3.1 8B
   download was stopped at the user's request (they were on mobile data); it finishes later on Wi-Fi, and
   Llama runs then, unchanged. At the user's request a third model is added: Mistral 7B Instruct as
   already on this Mac (Ollama `mistral:latest`, 7.2B, Q4_K_M, weights blob sha256 f5074b1221da), same
   prompts, temperature 0. Its predictions are Llama's ranges (15-35% supported closed-book, 90% or more
   with the passage), stated now, before it runs. The grading sheet is built only once all three models
   have answered, so grading stays blind across models. One leak to the grader: while testing the
   harness before freezing, the grader saw Mistral's two answers to me07 (closed-book: an IPC of 1.5,
   attributed to Intel's documentation; with the passage: 1.0, made up from PMC work). Frozen hash before
   this amendment: ff1aa9cf (commit 8c32f78).
2. **2027-01-02, still before any grading, after reading OTKnow (arXiv 2612.15217) in full.** Two
   additions, both approved by the user. (a) Reported alongside each row: supported out of the
   questions answered (answers graded D left out), as OTKnow reports accuracy over answered questions;
   a report-only change, the grades and their rule are untouched. (b) Claude's closed-book condition is
   run twice more (arms claude-closed-r2 and claude-closed-r3, 84 calls, inside the $3 cap), because
   Claude's temperature cannot be set from the command line, and OTKnow saw run-to-run spreads of up to
   11 points on small sets. The repeats go on the same blind sheet. Claude's closed-book result is
   reported as the mean of the three runs with its range, and the items whose grade changed between
   runs are listed. The predictions apply to the mean. Mistral and Llama run at temperature 0 and are
   not repeated. Frozen hash before this amendment: 8dbd43d0 (commit db23069).
