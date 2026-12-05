# Diagrams, batch 1: drawing clear qualitative diagrams

Sources, fetched 2026-12-06, saved in the skill's sources/ folder (not shipped), cited as whole pages; quotes checked by `agents/researcher/findings/cite-audit/diagrams_audit.py`, results in `verified.tsv`:
- c4-introduction, c4-notation, c4-checklist, c4-system-context, c4-container, c4-component, c4-dynamic, c4-faq, c4-what-is-a-container: Simon Brown, the C4 model, https://c4model.com (pages "Introduction", "Notation", "Software architecture diagram review checklist", the diagram pages, "FAQ" and "Container").
- gtw-illustrations: Google for Developers, Technical Writing Two, "Illustrating", https://developers.google.com/tech-writing/two/illustrations.
- mermaid-flowchart: Mermaid documentation, "Flowcharts - Basic Syntax" (the page describes version 12 defaults), https://mermaid.js.org/syntax/flowchart.html.

Recall before reading: experiments/diagrams-recall/memory.md (DG1–DG13). Points marked [inferred] are the card author's, not the sources'.

### diagram.pick-the-level
- ask: What question should this diagram answer, and at which level of zoom: the system in its world (who uses it, what it depends on), the applications and data stores inside it, the parts inside one application, or how pieces work together for one feature?
- drives: Which diagram to draw first, what belongs on it and what does not, and whether a second, more detailed diagram is needed at all.
- branches:
  - if this is the first diagram of a system -> draw the system context: your system as one box in the centre, surrounded by the people who use it and the other systems it talks to; leave out technologies and protocols; it is the one diagram the C4 model recommends for every team, and it suits non-technical readers (c4-system-context).
  - if the reader needs to see what runs -> zoom into a container diagram: the applications and data stores inside the system (a web app, a mobile app, a database, a bucket), the major technology choices and how they communicate; a C4 "container" is an application or data store, not a Docker container (c4-container, c4-what-is-a-container).
  - if you are tempted to draw the parts inside one application -> only if it adds value, and consider generating it from the code for long-lived documents, because it goes out of date fastest (c4-component, c4-faq).
  - if one feature involves a complicated sequence of calls -> a dynamic diagram (numbered interactions, or sequence style) for that one feature; use these sparingly (c4-dynamic).
  - in every case -> keep one level of abstraction per diagram; mixed levels are one of the common problems the C4 model lists (c4-introduction).
- skip when: [inferred] A single box with one arrow, which a sentence says better.
- story: The C4 model's opening contrast: ask a building's architect for its design and you get site plans, floor plans, elevations, cross-sections and detail drawings; ask a software developer and you are likely to get a confused mess of boxes and lines (c4-introduction).
- source: Simon Brown, the C4 model, "System context diagram" [c4-system-context]
- evidence:
  - "Draw a diagram showing your system as a box in the centre, surrounded by its users and the other systems that it interacts with." [c4-system-context]
  - "No, only create component diagrams if you feel they add value, and consider automating their creation for long-lived documentation." [c4-component]
  - "In the C4 model, a container represents an application or a data store." [c4-what-is-a-container]

### diagram.one-point-per-picture
- ask: What is the one thing the reader should take away from this diagram, and does it hold no more than a paragraph's worth of information; if not, which smaller diagrams should it become?
- drives: The caption, written before the drawing; what to cut; whether to split the diagram into an overview and zoomed-in parts; how many revisions to expect.
- branches:
  - before drawing -> write the caption first, then draw what best shows it; a good caption is brief, states the takeaway and tells the reader where to look; by convention it goes under the figure (gtw-illustrations).
  - if the diagram would need more than a paragraph, or more than five bullet points, to explain -> it is a visual run-on; split it (gtw-illustrations).
  - if the real system is complex -> organise it into subsystems: show the big picture first, then one illustration per subsystem, or expand the detail step by step in later figures (gtw-illustrations).
  - when revising -> ask how to simplify it, whether to split it, whether its text is readable against its background, and what the takeaway is; the first draft is seldom good enough (gtw-illustrations).
  - in every case -> [inferred] a diagram that opens a document should orient the reader (what this is, who uses it), not carry every decision; details belong in the later diagrams and the text.
- skip when: [inferred] The point is a list or a number; say it in words or a table.
- story: Before 1931 the London Tube map was drawn to scale, with above-ground roads and curving lines. Harry Beck removed the scale and the roads and kept only what riders needed, getting from station A to station B, and kept simplifying it for years; today's map still follows his design (gtw-illustrations).
- source: Google for Developers, Technical Writing Two, "Illustrating" [gtw-illustrations]
- evidence:
  - "It is often helpful to write the caption before creating the illustration." [gtw-illustrations]
  - "As a rule of thumb, don't put more than one paragraph's worth of information in a single diagram." [gtw-illustrations]
  - "His design instead focused on what people using the maps really cared about: getting from station A to station B." [gtw-illustrations]

### diagram.label-every-box-and-line
- ask: Could someone who was not in the room understand every box, line, colour and shape without being told: does the diagram have a title saying its type and scope, a key, a type and a short description for every element, and a label on every arrow saying what flows or depends, in the arrow's direction?
- drives: Titles, keys and labels; arrow direction and wording; whether colour, shape and line style carry meaning; the review before a diagram is shared.
- branches:
  - every diagram -> a title giving its type and scope ("System context diagram for ..."), and a key explaining shapes, colours, borders, line types and arrowheads, even for UML or ArchiMate readers who may not know the notation (c4-notation).
  - every element -> its type stated (person, software system, container, component), a short description of what it is responsible for, and, for containers and components, its technology (c4-notation).
  - every line -> one direction, labelled with intent and consistent with that direction; avoid single words such as "Uses"; between containers, name the technology or protocol (c4-notation).
  - if unsure whether lines show dependencies or data flow -> either works; make each label match its arrow's direction, and prefer explicit labels ("sends customer update events to" over "customer update events") (c4-faq).
  - if colour is used -> keep it consistent within and across diagrams, and check it survives black-and-white printing and colour blindness (c4-notation).
  - before sharing -> run the review checklist: title, type, scope and key; every element named, typed and described; every acronym, colour, shape, icon, border style and size understood; every arrow labelled, its description matching its direction (c4-checklist).
- skip when: [inferred] A sketch made and thrown away in a meeting; any diagram that will be read later needs the labels.
- story: The C4 model's list of common problems in ad hoc diagrams: notation not explained, purpose of elements ambiguous, relationships missing or unlabelled, generic terms such as "business logic", unexplained acronyms, missing technology choices, mixed levels of abstraction (c4-introduction).
- source: Simon Brown, the C4 model, "Notation" [c4-notation]
- evidence:
  - "Every diagram should have a title describing the diagram type and scope" [c4-notation]
  - "Every line should be labelled, the label being consistent with the direction and intent of the relationship" [c4-notation]
  - "Whichever you choose, make sure that the description of the line matches the direction of the arrow." [c4-faq]

### diagram.lead-the-eye
- ask: Where should the reader look first, and what path should the eye follow from there: is there one obvious starting point, does every arrow point one way, and is the part that matters marked so it stands out?
- drives: Placement of the subject (the centre, or the start of the flow), arrow directions, highlighting and callouts, use of colour, and whether the reader can follow the diagram without hunting.
- branches:
  - if the reader must find one part in a busy picture -> add a visual cue that breaks the pattern (an outline, a highlight) or a callout with an arrow; callouts are often better than a paragraph explaining the picture, and the text can then point straight at them (gtw-illustrations).
  - if arrows run both ways between the same boxes -> the direction of flow becomes unclear; split them into two labelled sets (for example calls one way, returns the other) (gtw-illustrations).
  - if colour pulls attention -> choose colours that do not overpower the diagram and pass contrast checks; remove colour that carries no meaning (gtw-illustrations).
  - for a context diagram -> put the system in the centre with its users and neighbours around it, so the reader starts at the subject (c4-system-context).
  - in every case -> [inferred] give the diagram one entry point (the user, or the event that starts the flow) and lay it out in one reading direction, top to bottom or left to right, so the eye is not sent back and forth.
- skip when: [inferred] Diagrams with so few elements that there is nothing to search for.
- story: Google's course shows a screenshot where readers cannot tell what is relevant, then the same screenshot with one red oval, and the reader's eye goes straight to it: "a shape that breaks the pattern" (gtw-illustrations).
- source: Google for Developers, Technical Writing Two, "Illustrating" [gtw-illustrations]
- evidence:
  - "Callouts in pictures are often better than paragraph long explanations of the pictures" [gtw-illustrations]
  - "The arrows point in both directions which makes it unclear which way the diagram flows." [gtw-illustrations]

### diagram.a-set-of-diagrams
- ask: When one diagram is not enough, do the diagrams read in a clear order, from the overview down, with the same names and notation in each and a visible step from one to the next?
- drives: The order of diagrams in a document, naming and notation shared across them, transitions in the text, and which diagrams to maintain by hand and which to generate.
- branches:
  - if a document has several diagrams -> keep notation (shapes, colours, line styles) and element names identical across them, make the reading order obvious, and make the transition from one to the next explicit; the C4 model lists the opposite of each as a common problem (c4-introduction).
  - if choosing the order -> start from the context diagram and zoom in: containers, then components, then code, like zooming a map (c4-introduction).
  - if deciding what to keep up to date -> the context diagram changes slowly, containers relatively slowly, components often, and code diagrams fastest; maintain the slow ones by hand, generate the fast ones or leave them out (c4-faq).
- skip when: [inferred] A single diagram.
- story: [inferred] A design document whose first diagram already shows every service and queue makes every later diagram a crop of it; starting with the context diagram gives each later one something to zoom into.
- source: Simon Brown, the C4 model, "Introduction" [c4-introduction]
- evidence:
  - "The logical order in which to read the diagrams isn’t clear." [c4-introduction]
  - "There is no clear transition between one diagram and the next." [c4-introduction]

### diagram.mermaid-in-practice
- ask: When the diagram is written as Mermaid text, what can you control (direction, grouping, layout, wrapping, shapes), and does the place it will be shown run the version you are writing for?
- drives: Flowchart direction, subgraphs and their own directions, the layout engine, label wrapping, and checking the renderer's Mermaid version before relying on newer features.
- branches:
  - to set the reading direction -> declare it on the first line: TB or TD (top to bottom) or LR (left to right); pick one and keep it (mermaid-flowchart).
  - to group parts (inside the system, outside it; one subsystem) -> use subgraphs, which can set their own direction (mermaid-flowchart).
  - if the layout wanders -> from version 12 flowcharts are laid out by ELK by default rather than Dagre, and a grid layout gives deterministic row and column placement (mermaid-flowchart).
  - if labels are long -> Markdown strings allow bold and italics and wrap text inside labels automatically (mermaid-flowchart).
  - in every case -> [inferred] the documentation describes the newest version; GitHub, IDEs and documentation sites may render an older one, so check the target before using version 12 features, and keep labels short enough that they read without wrapping.
- skip when: [inferred] The diagram is drawn in a visual tool rather than as text.
- story: [inferred] The same Mermaid source can lay out differently from one renderer to the next, which is why direction and grouping, the parts you state, matter more than the positions you hope for.
- source: Mermaid documentation, "Flowcharts - Basic Syntax" [mermaid-flowchart]
- evidence:
  - "For deterministic row and column placement, use the grid layout." [mermaid-flowchart]
  - "are laid out by ELK rather than Dagre" [mermaid-flowchart]
