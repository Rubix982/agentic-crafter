# Requirements as specification (Podeswa)

Source, from the user's library:
- podeswa: Howard Podeswa, *The Agile Guide to Business Analysis and Planning* (2021). The local copy covers the early chapters only (263 pages) and has no printed page numbers; cited by PDF page.

Outside-in acceptance tests are in goos.check-from-outside; what "done" means in aad.done-done; test-first coding in the coding-styles brain (style.test-first).

### podeswa.acceptance-criteria-first
- phase: what-working-means
- ask: Before a feature is built, by a developer or a model, are its acceptance criteria written as concrete examples, agreed by the people who want it, test it and build it, and kept in a form that can be run as tests?
- drives: Who writes acceptance criteria and when (before implementation); the format (Given-When-Then scenarios in feature files); a short three-way review (business, testing, development) of each feature; which criteria become automated acceptance tests.
- branches:
  - if criteria are written after the code -> they confirm what was built rather than guide it; specify them before implementation, with business stakeholders, testers and developers together (the "Triad") (podeswa pdf p. 89).
  - if requirements are prose descriptions -> write them as specific examples in Given-When-Then form; the same criteria then serve as test specifications and as requirements for developers (podeswa pdf p. 89).
  - if the criteria can be executed -> keep them in feature files and run them as tests, which moves finding problems earlier in the pipeline ("shift left") (podeswa pdf p. 89).
  - if a story's estimate is high -> ask which parts of its requirements drive the estimate, and look for a workaround that meets a similar business goal at lower cost (podeswa pdf p. 99).
  - if a model writes the implementation -> [inferred] give it the agreed scenarios as the specification and run them as its acceptance tests; scenarios it wrote itself after the code check its own reading, not the requirement.
- skip when: [inferred] Throwaway prototypes whose purpose is to discover what the requirement is.
- story: Podeswa's description of the analyst's role in DevOps: defining acceptance criteria before implementation so that they act both as the source of tests and as requirements developers work from (podeswa pdf p. 89).
- source: Podeswa, "The Agile Guide to Business Analysis and Planning", pdf p. 89 (sections on ATDD and DevOps; also p. 99)
- evidence: "serve as requirements, guiding the work of developers through specific examples"
