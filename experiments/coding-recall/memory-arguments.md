# R-151 · Function arguments (Clean Code ch. 3), from memory

Written 2026-12-05 by Claude from memory, before reading the pages.

Robert C. Martin, Clean Code (2008), ch. 3 "Functions"
- FA1 The ideal number of arguments is zero (niladic), then one (monadic), then two (dyadic); three (triadic) should be avoided where possible; more than three (polyadic) requires very special justification and shouldn't be used anyway.
- FA2 Arguments are hard from a testing point of view: every combination must be tested.
- FA3 Flag arguments are ugly: passing a boolean into a function loudly proclaims that the function does more than one thing; split it into two functions (e.g. render(true) → renderForSuite() and renderForSingleTest()).
- FA4 Argument objects: when a function needs more than two or three arguments, some of them likely belong in a class of their own (makeCircle(double x, double y, double radius) → makeCircle(Point center, double radius)).
- FA5 Output arguments should be avoided; if a function must change state, have it change the state of its owning object.
- FA6 Command Query Separation: functions should either do something or answer something, not both (e.g. set(attribute, value) returning boolean is confusing: if (set("username", "unclebob"))).
- FA7 Have no side effects: a function that promises one thing but also does another hidden thing (e.g. checkPassword that initialises the session) creates temporal coupling.
- FA8 Verbs and keywords: function names should encode argument order (assertExpectedEqualsActual).
