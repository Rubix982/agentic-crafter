---
name: diagrams-brain
description: How to draw clear qualitative diagrams of software systems and businesses, the kind a reader can follow on first sight. Choosing the diagram and its level of zoom (C4 system context, containers, components, dynamic diagrams for one feature); one point per picture, with the caption written first; splitting a busy diagram into an overview and zoomed-in parts; labelling every box and arrow (a title with type and scope, a key, element types and responsibilities, arrows that point one way and say what flows); leading the reader's eye from one starting point; sets of diagrams that read in order with shared names and notation; Mermaid's direction, grouping, layout and wrapping options. From the C4 model, Google's technical-writing course on illustrations and Mermaid's documentation, every quote checked. Use when drawing or reviewing an architecture, context, flow or capability diagram, a Mermaid chart in a design document or README, or when a diagram is cluttered, hard to follow, unlabelled or mixes levels of detail.
---

# Diagrams brain

Cards on drawing qualitative diagrams (boxes, arrows, flows), each with its question, what it drives, if → then branches, when to skip it, a story from the source, and quotes checked against the saved page. Six cards as of 2026-12-06 (`index | wc -l` for the current count).

Tool: `python3 <this skill's folder>/lookup.py`
Run each lookup as one plain `python3` command with the full path, several IDs per `show`; restricted sessions refuse `cd`, loops and shell variables.
- `index`: one line per card (short; read it whole).
- `search TEXT...`: top cards for a diagram question.
- `show ID...`: the whole card, then where each quote was checked.
- `page DOC`: the saved source, if it is on this machine; otherwise its URL and the recorded checks.

To draw a set of diagrams rather than consult the cards, use the `software-diagrams` skill: templates, a checker for these cards' rules and a renderer to look at the result.

## Workflow

1. **Write the caption first**: one sentence saying what the reader should take away. Draw what shows it.
2. **Pick the level** (diagram.pick-the-level). For the first diagram of a system, draw the context: the system in the centre, its users and neighbours around it.
3. **Draft the diagram**, then check it against the cards; the brain is small, so `show` all of them.
4. **If it needs more than a paragraph to explain, split it** into an overview and zoomed-in diagrams (diagram.one-point-per-picture, diagram.a-set-of-diagrams).
5. **Label and lead**: a title with type and scope, a key, every arrow one-way and labelled; one starting point and one reading direction (diagram.label-every-box-and-line, diagram.lead-the-eye).
6. **Put the caption under the diagram**, and in the text around it say what the diagram shows before what it means.

## Limits

- Six cards from three web sources (the C4 model, Google's technical-writing course, Mermaid's documentation); the user's library has no book on diagrams.
- Tested once with a person (E-073): diagrams drawn with these cards through the software-diagrams skill scored 10 and 10 against 5 and 6 for the original diagrams of the same two designs, rated blind by the user. One reader, two designs.
- Mermaid's page describes version 12; GitHub, IDEs and documentation sites may render an older version.
- Recall before reading (R-192): 10 of 13 claims fully supported, 2 partly (Mermaid's layout control, which has grown; "one entry point", which is the card author's inference), 1 not checkable (Tufte); the cards add the sources' specifics.
