# R-069 · Naming, from memory

Written 2026-12-04 by Claude from memory, before reading any source.

Clean Code (Martin, 2008), ch. 2 "Meaningful Names"
- NM1 Use intention-revealing names; if a name requires a comment, it does not reveal its intent.
- NM2 Avoid disinformation; make meaningful distinctions (no noise words such as Info or Data, no a1/a2); use pronounceable, searchable names.
- NM3 The length of a name should correspond to the size of its scope; single-letter names only as locals inside short methods.
- NM4 Classes are nouns, methods are verbs; one word per concept; don't pun.
- NM5 Avoid encodings: no Hungarian notation, no m_ member prefixes.

Rob Pike, "Notes on Programming in C" (1989)
- PK1 "Length is not a virtue in a name; clarity of expression is."
- PK2 A global variable used rarely may deserve a long name; a loop index should be i, not elementnumber.
- PK3 Procedure names should say what they do; function names should say what they return.
- PK4 Pike prefers short names in context ("maxphysaddr" style), and calls the long style a matter of taste that can obscure the code.
