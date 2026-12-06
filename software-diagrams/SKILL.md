---
name: software-diagrams
description: Draws software diagrams a reader can follow on first sight, for a design document, README, proposal or answer, and checks them before handing them over. Produces a short set in Mermaid, overview first (system context, then containers, then one step-by-step flow only where a flow is risky), each with a title, a key, labelled one-way arrows, a caption written first, and a plain opening paragraph before the first diagram. Checks every diagram with check.py (the diagrams brain's rules as errors and warnings) and renders it to an image with render.mjs so the layout itself is looked at (where the eye starts, crossing lines, width) and fixed. Use when asked to draw, redraw, improve or review an architecture, system, context, container, deployment or flow diagram, when a design or README needs diagrams, or when a diagram is cluttered, unlabelled, too wide or hard to follow.
---

# Software diagrams

This skill draws the diagrams; the diagrams brain (`diagrams-brain`, if installed) holds the cards it follows, with their sources. Card ids are given in brackets so you can `show` them there.

Files in this folder:
- `templates.md`: Mermaid patterns for a context diagram, a container diagram and a step-by-step flow, with the element label format, shapes, colours and the layout choices that held up when rendered.
- `examples/good.md`: a complete small set (opening, three diagrams, captions) that passes every check; `examples/bad.md`: one planted fault per rule.
- `check.py FILE.md|FILE.mmd`: the rules as ERROR and WARN lines; exits 1 on any error. Standard library only.
- `render.mjs FILE.md OUTDIR`: renders every Mermaid block to SVG and PNG through a local Chromium browser and reports each one's size, warning when it is much wider than tall. Needs Node, `mermaid` and `puppeteer-core` in a tools folder (see Setup).

## Workflow

1. **Decide who reads it and what they need to know.** One sentence. A founder deciding what to build needs a different set from an engineer joining the team.
2. **Write the opening first, in plain words** (T-041). Before any diagram, one short paragraph: what the system is, who uses it, and what it connects to. No component names the reader has not met. Then introduce each diagram with one sentence saying what it shows.
3. **Plan the set, captions first** (diagram.one-point-per-picture, diagram.a-set-of-diagrams). Write the caption of each diagram before drawing it: the one thing to take away.
   - Always a **system context** diagram first (diagram.pick-the-level).
   - A **container** diagram only if the reader needs to see what runs and where data lives.
   - A **step-by-step flow** only for a flow that is risky or easy to get wrong, at most two.
   - No component or code diagrams unless asked.
4. **Draw each from `templates.md`.** One level of detail per diagram; the same names and colours in every diagram of the set; every arrow one way, labelled with what flows or what it asks.
5. **Check:** `python3 <this folder>/check.py FILE.md`. Fix every ERROR. Fix each WARN, or keep it and say why in one line to the user.
6. **Render and look:** `node <this folder>/render.mjs FILE.md OUTDIR`, then open each PNG with the Read tool. Look for: where the eye lands first (it should be the users or the start of the flow, not the key); lines that cross or run through boxes; labels on top of each other; a width warning. Fix by reordering elements, changing direction, moving the key last, or splitting the diagram. Render again; stop after three rounds and say what is left.
7. **Hand over** the markdown: the opening, each diagram with its sentence before it and its caption under it, then the detail. Mention any warning you kept.

If rendering is not available (no Node, no browser), do steps 1 to 5, say the diagrams were checked but not looked at, and give the user the command to render them.

## Setup for rendering

Once per machine, in a tools folder (this project uses `tools/mermaid/`, gitignored):

```sh
mkdir -p tools/mermaid && cd tools/mermaid
echo '{"private":true}' > package.json
PUPPETEER_SKIP_DOWNLOAD=1 npm install --ignore-scripts mermaid puppeteer-core
node_modules/.bin/browsers install chrome-headless-shell@stable --path "$PWD/browsers"   # about 100 MB, never opens a window
```

`render.mjs` looks for the tools in `$MERMAID_TOOLS`, then `<this folder>/tools`, then `../tools/mermaid`, and drives Chrome's headless shell from `<tools>/browsers`, or the browser in `$DIAGRAM_BROWSER`. It loads `mermaid.min.js` from disk and makes no network calls. Desktop browsers were tried first: Dia worked but opened a visible demo window on every run, and Arc never answered the browser-control handshake. Mermaid's own `mmdc` command failed under Dia (its request interception returned 404s), which is why this renderer exists.

## Limits

- `check.py` checks what can be read from the Mermaid text: titles, direction, arrow labels, size, keys, descriptions, captions, names across a set. It cannot see layout; that is what rendering and looking are for. The size thresholds (warn above 9 elements, error above 12) are this skill's, not the sources'.
- Validated on one good set (0 findings) and one bad set with a planted fault for each rule (all found) (E-072).
- Read by a person once (E-073): the user, rating blind, scored this skill's diagrams 10 and 10 against 5 and 6 for the original single diagrams of the same two designs, and the plain opening 8 and 10 against 5 and 5. One reader, who knew what had been built and could probably tell the versions apart. The reader's notes: the old diagrams explained internal flows before what the product is for.
- Flowcharts and sequence diagrams only; other Mermaid types are skipped by the checker.
- The layout choices in `templates.md` come from rendering a handful of diagrams with Mermaid 12; other versions and renderers (GitHub, IDEs) may lay the same text out differently.
