# Requirements as specification (Podeswa)

Source, from the user's library:
- podeswa: Howard Podeswa, *The Agile Guide to Business Analysis and Planning* (2021). The local copy covers the early chapters only (263 pages) and has no printed page numbers; cited by PDF page.

- sommerville: Ian Sommerville, *Software Engineering*, 9th ed. (2011), from the user's library, cited by printed page (added R-157).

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

### sommerville.nonfunctional-requirements
- phase: what-working-means
- ask: Beyond what the system does, what must be true of it (speed, availability, reliability, security, usability, size, the standards and laws it must meet), is each stated as a number or a check that a test could fail, and which of them conflict?
- drives: A short list of non-functional requirements with a measure for each (response time, availability window, mean time to failure, time to restart, training time); where each comes from (the product, the organisation, outside rules); the tests or monitors that will check them; the conflicts to decide early (security against usability, mobile access against a card reader).
- branches:
  - if a requirement is a goal ("easy to use", "recovers quickly", "fast") -> rewrite it with a measure: speed as transactions per second or response time, reliability as mean time to failure or availability, robustness as time to restart or probability of data corruption on failure, ease of use as training time (pp. 89–90).
  - if a non-functional requirement fails -> the whole system can be unusable, while users can usually work around a missing function: an aircraft system that misses its reliability requirement is not certified (p. 87).
  - if you list them -> sort by origin: product requirements (performance, space, dependability, security, usability), organisational ones (operational process, development process, environment) and external ones (regulatory, ethical, legislative, including privacy and safety) (p. 88).
  - if a security or other non-functional requirement is written down -> expect it to generate functional ones (limiting access to authorised users means building authentication) and to conflict with others (card-reader sign-in against mobile access from laptops) (pp. 85, 90).
  - if no metric fits (maintainability) or the customer cannot relate to a number -> say so explicitly rather than leave a vague goal; measuring some requirements can cost more than the customer will pay for (p. 90).
  - if functional requirements are ambiguous -> developers tend to read them in the way that simplifies implementation, which is often not what the customer meant; that is a main source of rework (p. 86).
- skip when: [inferred] A throwaway prototype whose only requirement is to show the idea; once real users or data arrive, write at least availability, response time and the privacy rules down.
- story: Sommerville's availability example: the clinic system "shall be available to all clinics during normal working hours (Mon–Fri, 08.30–17.30). Downtime within normal working hours shall not exceed five seconds in any one day." It names no function, only a constraint the designers must meet (p. 89).
- source: Sommerville, "Software Engineering", p. 87 (ch. 4, "Non-functional requirements"; also pp. 85–90)
- evidence: "Non-functional requirements are often more critical than individual functional requirements."

### sommerville.requirements-validation
- phase: what-working-means
- ask: Before building, has the set of requirements been checked as a whole: does it meet users' real needs, do any requirements contradict each other, is anything missing, can it be built with the technology, budget and time available, and could a test show each one is met?
- drives: A review of the requirements (or the PoC brief, or an AI-written spec) by the people who will use and build the system; a prototype users can try; tests drafted from each requirement before code; a list of which requirements are likely to change; how changes will be proposed and costed once building starts.
- branches:
  - if the requirements have not been reviewed as a set -> run the five checks: validity (the real needs, a compromise across stakeholders), consistency (no contradictory constraints or two descriptions of one function), completeness (all functions and constraints), realism (buildable with today's technology, budget and schedule), verifiability (tests could show each is met) (p. 110).
  - if a requirements error is found late -> fixing it usually costs much more than a design or coding error, because design and implementation change and everything must be re-tested (p. 110).
  - if you are unsure whether a requirement is right -> try one of three techniques: a review by a team, a prototype users can experiment with, or writing the test first; if a test is hard to design, the requirement will be hard to implement and should be reconsidered (p. 111; podeswa.acceptance-criteria-first).
  - if the requirements have been agreed -> expect them to change anyway: users find it hard to picture a system in use, so validation rarely finds every problem; plan how changes will be proposed, costed and traced (pp. 111–112).
  - if you want to know which requirements will move -> separate enduring ones, tied to the core work of the business, from volatile ones, tied to how the work is currently done (p. 112).
- skip when: [inferred] A one-person prototype whose only purpose is to learn; the moment someone else pays for or depends on it, run the five checks.
- story: Sommerville's warning about the limit of the method: it is hard even for skilled professionals, and harder for users, to picture the system in operation and judge whether it fits their work, so requirements problems keep surfacing after the document is agreed (p. 111).
- source: Sommerville, "Software Engineering", p. 111 (ch. 4.6, "Requirements validation"; also pp. 110, 112)
- evidence: "If a test is difficult or impossible to design, this usually means that the requirements will be difficult to implement and should be reconsidered."
