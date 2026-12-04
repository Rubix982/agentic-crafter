# R-152 · Programming by Coincidence (The Pragmatic Programmer), from memory

Written 2026-12-05 by Claude from memory, before reading the section.

Andrew Hunt & David Thomas, The Pragmatic Programmer (1999), "Programming by Coincidence"
- PC1 Opening analogy: a soldier in a minefield who has crossed safely so far concludes the field is safe; programmers likewise conclude code is correct because it hasn't failed yet.
- PC2 Fred's story: he adds code, tries it, it seems to work, adds more; eventually it stops working and he can't fix it because he never knew why it worked.
- PC3 Accidents of implementation: code that works because of how a routine happens to be implemented (e.g. calling a routine with bad data that happens to work, relying on undocumented behaviour or call order); when the implementation changes, the code breaks.
- PC4 Accidents of context: relying on the environment (a GUI being present, an English locale, a particular directory or user).
- PC5 Implicit assumptions: coincidences at the level of assumptions; don't assume it, prove it.
- PC6 How to program deliberately: always be aware of what you are doing; don't code blindfolded (in technology you don't understand); proceed from a plan; rely only on reliable things (documented behaviour); document assumptions (design by contract); test assumptions as well as code; prioritise effort; don't be a slave to history (refactor).
- PC7 Tip: "Don't Program by Coincidence".
