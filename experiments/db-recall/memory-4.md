# R-092 · Normalise or denormalise, from memory

Written 2026-12-04 by Claude from memory, before reading the chapter.

Elmasri & Navathe, Fundamentals of Database Systems, 7th ed., chapter 14
- NF1 Four informal design guidelines: make each relation's meaning clear (do not mix attributes of several entity or relationship types); avoid insertion, deletion and modification anomalies; avoid attributes that are often NULL; avoid designs whose joins produce spurious tuples (keep joins lossless).
- NF2 The EMP_DEPT example: storing department details with each employee causes insertion anomalies (a department with no employees cannot be stored), deletion anomalies (deleting the last employee loses the department), and modification anomalies (changing a department's manager means updating many rows, risking inconsistency).
- NF3 First normal form: atomic values only; second: no non-key attribute depends on part of a key; third: no non-key attribute depends transitively on the key through another non-key attribute; Boyce-Codd: every determinant is a superkey.
- NF4 Denormalisation stores joins of normalised relations as base relations to make queries faster, accepting redundancy and its update problems.
- NF5 Normal forms alone do not guarantee a good design; decompositions also need the lossless join (nonadditive join) property and, ideally, dependency preservation.
