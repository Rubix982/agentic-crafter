# Search ranking evaluation cards

Sources:
- book ir: Manning, Raghavan & Schütze, "Introduction to Information Retrieval" (Cambridge University Press, 2008; online edition 2009), chapter 8 "Evaluation in information retrieval". Cited by printed page.
- doc ir-joachims-2005: Joachims, Granka, Pan, Hembrooke & Gay, "Accurately Interpreting Clickthrough Data as Implicit Feedback" (SIGIR 2005), https://www.cs.cornell.edu/people/tj/publications/joachims_etal_05a.pdf, fetched 2026-11-28. Cited by PDF page. An eye-tracking lab study of Google results with 34 and then 22 Cornell undergraduates.
- doc ir-thomas-2024: Thomas, Spielman, Craswell & Mitra, "Large Language Models can Accurately Predict Searcher Preferences" (SIGIR 2024; arXiv 2309.10621v3), https://arxiv.org/pdf/2309.10621, fetched 2026-11-28. Cited by PDF page. Microsoft authors reporting Bing's own labelling.

### ir.test-collection
- phase: first-slice
- ask: Before ranking is changed, is there a fixed test set (a document collection, at least 50 information needs written by people who know the domain, and relevance judgments for them) on which every version is compared, with tuning done on a separate development set?
- drives: A test set of documents, needs and judgments; who writes the needs; which documents get judged; a development set kept apart from the test set; how much to trust absolute scores.
- branches:
  - size -> results vary a lot across needs and documents, so average over many; about 50 information needs is the usual minimum (p. 152).
  - judge against the need, not the query words -> a document is relevant if it addresses what the person wanted, not because it contains the words typed (p. 152).
  - if parameters are tuned on the test set -> the score overstates real performance; tune on a development set and report on the test set (p. 153).
  - needs should be written by domain experts and resemble real use; random combinations of query terms do not (p. 164).
  - if judging every document is too costly -> judge only the pooled top k results of the systems being compared, plus any found by expert searchers (p. 164).
  - judges agree only moderately (kappa usually 0.67–0.8 in TREC); swapping one judge for another changes absolute scores a lot but rarely changes which system wins, so use the set to compare versions, not to claim an absolute quality level (p. 166).
  - compare applied.eval-from-day-one (assertions and model judges for generated answers) and sre.late-vs-wrong-data ("golden data" when no correct output is known).
- skip when: [inferred] Ranking is never tuned, for example a fixed keyword search over a small corpus.
- source: Manning, Raghavan & Schütze, "Introduction to Information Retrieval" (2008), section 8.1 "Information retrieval system evaluation", p. 152 (also pp. 153, 164, 166)
- evidence: "As a rule of thumb, 50 information needs has usually been found to be a sufficient minimum."

### ir.which-metric
- phase: domain
- ask: Which number will say that search got better: precision in the top few results, a graded measure over the top results, or a user outcome such as time spent finding information?
- drives: The headline search metric; whether judgments are binary or graded; how many results per query are judged; whether user studies are run.
- branches:
  - if users look only at the first page (web search) -> measure precision at k (e.g. top 10); it needs no count of all relevant documents, but it is the least stable common measure and averages badly across queries; R-precision corrects for how many relevant documents a query has (p. 161).
  - if relevance is graded (highly relevant, somewhat relevant) -> NDCG over the top k results (pp. 162–163).
  - scores swing between needs (MAP from 0.1 to 0.7 within one system), more than between systems on the same need, so the set of needs must be large and varied (p. 161).
  - if it is an enterprise intranet search -> the measure that matters is more likely user productivity, the time people spend looking for information they need (p. 169).
  - user studies measure satisfaction directly but are slow, costly and hard to run well; relevance is the cheaper stand-in (p. 169).
  - [inferred] for an assistant that answers rather than lists, the top few retrieved passages feed the answer, so precision in the top k is the closest offline measure; see applied.hallucination-guardrails for the answer itself.
- skip when: [inferred] No ranking decisions are being made.
- source: Manning, Raghavan & Schütze, "Introduction to Information Retrieval" (2008), section 8.6.2 "User utility", p. 169 (also section 8.4, pp. 161–163)
- evidence: "For an “enterprise” (company, government, or academic) intranet search engine, the relevant metric is more likely to be user productivity"

### ir.ab-test-ranking
- phase: operate
- ask: Will ranking changes be tried on a small random share of live users before everyone gets them, and is the user base large enough for such a test to show the effect?
- drives: Traffic splitting for ranking variants; the share of users in a test; which live measures decide (clicks on the top result, any first-page click); one change per test.
- branches:
  - change exactly one thing, send a small random share of traffic (say 1–10% of users) to the variant, and compare live measures such as how often people click the top result or any first-page result (p. 170).
  - with a large enough user base, even very small effects can be measured; A/B tests are easy to deploy and explain, which is why they are used over multivariate designs (p. 170).
  - clicks used as the measure are biased by position; see ir.clicks-are-relative before reading them.
  - [inferred] if each customer has its own small user base (enterprise search) -> a per-customer test detects only large effects; pooling across customers needs aggregate measures that do not expose any customer's content (see saas.isolation-not-auth).
  - compare sre.canary-before-full-rollout, which tests a change for breakage, not for quality.
- skip when: [inferred] Few users, or no ranking changes planned.
- source: Manning, Raghavan & Schütze, "Introduction to Information Retrieval" (2008), section 8.6.3 "Refining a deployed system", p. 170
- evidence: "precisely one thing is changed between the current system and a proposed system"

### ir.clicks-are-relative
- phase: operate
- ask: If clicks are used to judge or train ranking, are they read as "this result was preferred over the ones the user skipped above it", rather than "a clicked result is relevant"?
- drives: How click logs become labels or metrics; logging of what was shown and in what order; whether clicks alone are trusted.
- branches:
  - if a click is read as a relevance judgment -> it is biased: people click higher-ranked results more even when a lower abstract is more relevant (trust bias), and how much they click depends on the quality of the other results shown (quality bias) (p. 1).
  - the trust bias held when the top two results were secretly swapped: users still favoured the top position (p. 5).
  - read clicks as relative preferences: a clicked result beats unclicked results ranked above it ("Click > Skip Above"); this agreed with explicit judgments 80.8% of the time, against 89.5% agreement between two human judges (p. 6).
  - so log the full ranked list shown with each click, not only the clicked item (p. 6, [inferred] from how the strategies are computed).
  - limits: a 2005 lab study of web search with 34 and 22 undergraduates (pp. 2–3).
  - feeds ir.ab-test-ranking and ir.test-collection.
- skip when: [inferred] Too little traffic for click patterns to mean anything.
- source: Joachims et al., "Accurately Interpreting Clickthrough Data as Implicit Feedback" (SIGIR 2005), section "Abstract", p. 1 (also pp. 2–3, 5, 6) [doc ir-joachims-2005]
- evidence: "relative preferences derived from clicks are reasonably accurate on average"

### ir.model-relevance-labels
- phase: first-slice
- ask: Where will relevance labels come from (employees, hired judges, a language model, or feedback from the people who searched), and what checks the labeller against the searchers' own judgments?
- drives: A small "gold" set of labels from real searchers; choice of labelling model and prompt; labelling cost and turnaround; ongoing monitoring of the labeller.
- branches:
  - gold labels -> best from the person who had the need, in context; third-party judges err when they misread what the searcher wanted (pp. 1–2).
  - use the gold set to select the model and prompt whose labels agree best with it, then label at scale (pp. 1, 9).
  - at Bing, against typical crowd workers: model labels +28% accuracy at 1/20 the cost and 10× the throughput; employees +24% at 8× the cost; the authors note this depends on their own resources and contracts (p. 8, Table 4).
  - retraining parts of Bing's ranker on model labels, all else the same, gave about six months' relevance improvement in one step (p. 9).
  - model labels vary unpredictably with small paraphrases of the prompt, so keep the gold set and keep checking against it (p. 1).
  - [inferred] if staff may not read customer data -> the labelling model can run inside the customer's environment, with gold labels from that customer's own users' feedback; nobody outside reads the documents. Compare applied.eval-from-day-one on model judges.
- skip when: [inferred] No offline evaluation is planned.
- source: Thomas et al., "Large Language Models can Accurately Predict Searcher Preferences" (SIGIR 2024), section 7 "Concluding remarks", p. 9 (also abstract p. 1; pp. 2, 8) [doc ir-thomas-2024]
- evidence: "we collect high-quality gold labels from searchers themselves and use these labels to evaluate and select prompts for an LLM"

### ir.index-terms
- phase: data
- ask: Before building or tuning a keyword search, how will text become index terms: how is it split into tokens, are common words dropped, is case folded, are words stemmed; and what does each choice gain in recall and lose in precision for this product's queries?
- drives: The tokeniser and per-language settings; the stop list (or none); case folding; stemming or lemmatisation, or neither; phrase search support; which query examples are used to judge the choices (see ir.which-metric).
- branches:
  - if the product's text includes Chinese, Japanese, Korean or Thai -> words are not separated by spaces, so text must be segmented into words first; German-style compounds may need splitting (ir p. 25).
  - if you plan a stop list -> it shrinks the index, but phrase searches suffer ("flights to London", "To be or not to be"); systems have moved from lists of 200–300 terms to 7–12 to none, and "Web search engines generally do not use stop lists" because compression and term weighting make common words cheap and low-impact (ir p. 27).
  - if you lowercase everything -> it matches "Automobile" at the start of a sentence and users who type "ferrari", but merges names that differ only by case, such as the Fed and fed (ir p. 30).
  - if you add stemming -> it raises recall and lowers precision; for English it "tends not to improve" retrieval in aggregate, helping some queries a lot and hurting others as much; the Porter stemmer turns operate, operating, operational and operative all into "oper", which damages queries such as "operational research" or "operating system" (ir p. 34).
  - if you consider lemmatisation instead -> it does not completely fix that, because particular word forms occur in particular phrases (ir p. 34).
  - in every case -> judge the choices on a sample of your own users' queries, not by default; this project's own test (E-038) found no gain from light stemming on its card search. [inferred]
- skip when: [inferred] Search over short structured fields (names, codes, IDs), where exact or prefix matching is enough.
- story: The book's three stemmers on one sentence: Lovins, Porter and Paice cut "such an analysis can reveal features" into three different sets of fragments, from "analys can reve featur" to "analys can rev feat" (ir p. 34).
- source: Manning, Raghavan & Schütze, "Introduction to Information Retrieval", p. 34 (ch. 2; also pp. 25, 27, 30)
- evidence: "Stemming increases recall while harming precision."
