# E-065 · Rewording the cards search finds worst, tested on questions not seen while rewording (T-013)

**Why.** E-064 found 8 expected cards outside the top 20 on public questions. T-013 asked whether rewording such cards' questions in a designer's words brings them up, "without a test written after seeing the answer"; the E-064 questions were seen, so they can only show a fitted gain.

**Targets.** The 8 cards E-064 ranked below 20: pragprog.test-the-risky-parts-cheaply, ddd.rule-as-object, microservices.api-change-policy, pragprog.one-change-one-module, cleanarch.data-shapes-across-boundaries, ddia.isolation-level, ddia.clocks, cron.scheduled-jobs.

**Rewording rules** (written and pushed in `rewording.tsv` before any hold-out question is read). For each target, a new `ask:` line: the same question in plain words a designer would use about their own system, keeping the meaning and the card's scope; at most about one and a half times the old length; no list of keywords; the E-064 questions may be used as a cue (development set).

**Hold-out set** (`select.py`). The system-design candidates of E-051 (`experiments/public-briefs/sources/candidates-system.json`, ranked by score, fetched by E-051's frozen rule) at ranks 11 to 25, screened in order by E-051's rule (asks how to design or structure a system or a major part of one, for the poster's own project); the first eight that pass. Expected cards for each are fixed from the index before any search.

**Measure** (`run.py`, E-038's base BM25, as `lookup.py search`). Expected links in the top 20, with the old and the new wording of the 8 targets, on the development set (E-064's 21 links) and on the hold-out set.

**Predictions** (frozen with this file).
1. Development (fitted, reported as such): at least 5 of the 8 missed target links move into the top 20.
2. Hold-out: total expected links in the top 20 with the new wording are at least as many as with the old; any hold-out links to target cards rank higher on average.
The rewording ships into the cards if prediction 2 holds; otherwise it is reverted and only reported.

**Limits.** Eight targets; a small hold-out that may touch few of them; expected cards are the card author's choice.
