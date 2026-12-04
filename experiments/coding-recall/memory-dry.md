# R-155 · The Evils of Duplication / DRY (The Pragmatic Programmer), from memory

Written 2026-12-05 by Claude from memory, before reading the section.

Andrew Hunt & David Thomas, The Pragmatic Programmer (1999), "The Evils of Duplication"
- DR1 The DRY principle: "Every piece of knowledge must have a single, unambiguous, authoritative representation within a system."
- DR2 DRY is about knowledge, not just code: duplicated documentation, data schemas, comments that restate code, and the same fact in two places all violate it.
- DR3 Four kinds of duplication: imposed (the environment seems to require it, e.g. multiple languages or documentation), inadvertent (developers don't realise they are duplicating, e.g. a design flaw such as storing derived data), impatient (laziness, copying because it's easier), and interdeveloper (several people on a team duplicate the same thing).
- DR4 Remedies: code generators for imposed duplication (e.g. generating structures from a schema), comments that say why rather than restate code, normalising data (the Line class storing start, end and length example), communication among developers (a project librarian).
- DR5 Tip: "Make It Easy to Reuse": if it isn't easy, people won't.
