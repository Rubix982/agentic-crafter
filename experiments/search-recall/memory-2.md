# R-094 · Turning text into index terms (IIR ch. 2), from memory

Written 2026-12-04 by Claude from memory, before reading the chapter.

Manning, Raghavan & Schütze, Introduction to Information Retrieval (2008), chapter 2
- IR1 Tokenisation depends on language: apostrophes and hyphens are ambiguous in English, German compounds may need splitting, and Chinese and Japanese are written without spaces, so word segmentation is needed.
- IR2 Stop words: dropping very common words was common practice, but web search engines generally do not use stop lists, because good compression and query optimisation make keeping them cheap, and phrase queries such as "to be or not to be" need them.
- IR3 Case folding (lowercasing) usually helps, but loses distinctions such as "C.A.T." against "cat" or a name against a common word.
- IR4 Stemming increases recall while harming precision; for English the gains are modest and mixed; it helps more in languages with rich morphology.
- IR5 Porter's algorithm (1980) is the most common English stemmer; lemmatisation uses vocabulary and morphological analysis instead of suffix rules; aggressive stemming conflates words such as "operate", "operational" and "operative" into one stem, hurting precision.
