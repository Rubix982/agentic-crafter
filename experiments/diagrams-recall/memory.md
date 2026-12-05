# R-192 · Qualitative diagrams, from memory

Written 2026-12-06 by Claude from memory, before reading any source.

DG1 The C4 model (Simon Brown) draws software at four levels of zoom: system Context, Containers, Components, Code; most teams only need the first two.
DG2 A C4 "container" is a separately running or deployable unit (a web app, a database, a mobile app, a serverless function), not a Docker container.
DG3 C4 is notation-independent; every diagram should have a title and a key; each element shows its name, its type, its technology (for containers and components) and a short description of what it does.
DG4 Relationships are one-directional arrows, each labelled with its intent ("reads from", "sends email using") and, between containers, the technology or protocol.
DG5 Do not mix levels of abstraction in one diagram; each diagram has one scope.
DG6 Supplementary C4 diagrams: system landscape, dynamic diagrams (how elements collaborate for one feature, like a sequence), deployment diagrams.
DG7 C4 has a diagram review checklist: diagram type and scope stated, a key, every element with a name, type and description, every line labelled, acronyms explained.
DG8 Google's technical writing course: write the caption before drawing, and make the caption say the point of the figure.
DG9 Constrain the amount of information in one drawing; split a complex diagram into several, starting with an overview and then zooming in.
DG10 Focus the reader's attention on the part that matters (callouts, highlighting).
DG11 Mermaid flowcharts: direction set with TD or LR; subgraphs group nodes; the layout is automatic, with little control over where things go; long labels hurt readability.
DG12 Tufte: maximise the share of ink that carries information; remove decoration ("chartjunk").
DG13 A diagram should have one entry point and a reading order (left to right or top to bottom).
