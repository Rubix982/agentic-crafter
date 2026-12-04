# Requirements as specification (Podeswa)

Source, from the user's library:
- podeswa: Howard Podeswa, *The Agile Guide to Business Analysis and Planning* (2021). The local copy covers the early chapters only (263 pages) and has no printed page numbers; cited by PDF page.

Web sources, fetched 2026-12-04, cited as whole documents (added R-114):
- doc stories-patton: Jeff Patton, "The New User Story Backlog is a Map" (8 October 2008), https://jpattonassociates.com/the-new-backlog/.
- doc stories-wake: Bill Wake, "INVEST in Good Stories, and SMART Tasks" (17 August 2003), https://xp123.com/invest-in-good-stories-and-smart-tasks/.
- doc stories-lawrence: Richard Lawrence and Peter Green (Humanizing Work), "The Humanizing Work Guide to Splitting User Stories", https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/.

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

### stories.map-the-first-release
- phase: first-slice
- ask: Before building, is the product laid out as a map (the user's activities left to right in the order you would explain them, with the smaller stories hanging under each), and is the first release a line across the whole map, the smallest system that works end to end, rather than the first few features built completely?
- drives: The backbone (activities in narrative order); priority by height under each activity; release lines across the map; the first slice as a walking skeleton; walking the map with users to find missing steps; keeping the map visible as the planning board.
- branches:
  - if the plan is a flat, ranked backlog -> it loses the whole: it cannot explain what the system does, and it is poor at showing whether stories are missing; Patton calls it "a bag of context-free mulch" (stories-patton).
  - if you are choosing the first release -> do not rank backbone items against each other; rank the stories under them, and the stories placed highest together describe the smallest system with end-to-end functionality, what Alistair Cockburn calls the walking skeleton (stories-patton).
  - if you would finish one feature before starting the next -> build all the major features a little at a time, moving across the backbone and down each column, so you "never release a car without brakes" (stories-patton).
  - if the map was drafted without users -> walk it with them; Patton often hears "you've missed a couple steps here" (stories-patton).
  - if a large story is broken into smaller ones -> keep the large one on the map as context instead of replacing it with its pieces (stories-patton).
  - if you are adding a few features to an existing product -> rank the features, then draw a small map for each (about ten cards) and build a tiny walking skeleton of it (stories-patton).
  - if you plan in quarters or releases -> Podeswa uses the story map with the minimum viable product to plan the quarter, and as a wall chart of how stories roll out across a release (Podeswa, pdf pp. 87, 110).
- skip when: [inferred] A change small enough to be one story; a map of three cards is a list.
- story: Patton and Gary mapped Mimi (Music Industry Marketing Interface) in a day; when it came to ranking, the first release focused on a band member promoting a gig in a club. Mimi shipped and, as Patton wrote in 2008, was sending close to four million messages a month, and the first day's map still described it (stories-patton).
- source: Jeff Patton, "The New User Story Backlog is a Map" (8 October 2008) [doc stories-patton]
- evidence: "all the stories placed high on the story map describe the smallest possible system you could build that would give you end to end functionality"

### stories.split-thin-vertical
- phase: first-slice
- ask: When a story is too big to finish in a few days, is it split into thinner stories that each still change what a user can do (through every layer it needs), rather than into layers or technical tasks; and of the possible splits, which one lets you drop the low-value part?
- drives: An INVEST check before splitting; which splitting pattern applies; the choice between splits; when to defer performance or security; spikes as the last resort; how an AI agent's plan is cut.
- branches:
  - if a "story" is a layer or a task (the schema, the API, "as a developer I want ...") -> it is not a story; Wake's picture is a layered cake, and a split should slice vertically through the layers so each slice gives the customer the essence of the whole; a split by layer may be small but fails independent and valuable (stories-wake; stories-lawrence).
  - before splitting -> check the story against INVEST (independent, negotiable, valuable, estimable, small, testable) apart from small; most "unsplittable" stories turn out to be tasks or components posing as stories (stories-wake; stories-lawrence).
  - if the story is a workflow -> build the simple end-to-end case first (often the beginning and the end), then add the middle steps and special cases; splitting one step at a time from beginning to end is the wrong way (stories-lawrence).
  - if it says "manage" -> split by operation; if it hides several business rules or data variations -> one story per rule or variation, adding variations just in time after the simplest version works (stories-lawrence).
  - if most of the effort goes into the first case (the first of four card types) -> split into "one of them" and "the rest", deferring which one comes first (stories-lawrence).
  - if the story keeps growing in discussion -> ask "What's the simplest version of this?" and move every variation into its own story (stories-lawrence).
  - if speed, security or scale is the hard part -> make it work, then make it fast, but do not call a story done when it is not, or debt piles up (stories-lawrence).
  - if the implementation is poorly understood -> a time-boxed spike whose acceptance criteria are the questions to answer; the last resort after the other eight patterns (stories-lawrence).
  - if several splits fit -> choose the one that lets you throw a low-value story away, then the one giving more equally sized stories (stories-lawrence).
  - if an AI agent plans the work -> [inferred] ask for the plan as vertical slices that each end in something runnable; a plan by layer (models, then API, then UI) is the split both sources reject.
- skip when: [inferred] The story already fits in a few days and still changes what a user can do.
- story: For a search of transport providers by trip origin and destination, full geographic modelling could have used up the whole budget; Lawrence's team started with counties, then added cities, towns and neighbourhoods, and separate origin and destination areas, as new provider data showed they were needed (stories-lawrence).
- source: Humanizing Work (Richard Lawrence and Peter Green), "The Humanizing Work Guide to Splitting User Stories" [doc stories-lawrence]
- evidence: "Either way, the most obvious split—one step at a time from beginning to end—is the wrong way to go."
