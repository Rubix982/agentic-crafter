# Templates

Copy one, rename, delete what you do not need. Every template already passes `check.py`. `examples/good.md` shows all three together around a short design, with the opening and captions.

## Element labels

`"<b>Name</b><br/>[Type: technology]<br/>What it is responsible for"`: name first, its type (and, for containers, its technology) in brackets, then one short line on what it does (diagram.label-every-box-and-line). Keep the name under 40 characters and the last line under about 40.

Shapes and colours, the C4 model's conventions, so shape still carries meaning when printed in black and white:

| element | shape | class |
|---|---|---|
| person | `id(["..."])` (rounded) | `person` |
| the system being described | `id["..."]` | `system` |
| a container (app, job, service) | `id["..."]` | `container` |
| a data store | `id[("...")]` (cylinder) | `container` |
| a system outside your control | `id["..."]` | `external` |

```
classDef person fill:#08427b,color:#fff,stroke:#052e56
classDef system fill:#1168bd,color:#fff,stroke:#0b4884
classDef container fill:#438dd5,color:#fff,stroke:#2e6295
classDef external fill:#8a8a8a,color:#fff,stroke:#5c5c5c
```

## Layout choices that held up when rendered (E-072)

- **Top to bottom (`flowchart TB`) whenever there is a key.** Left to right with a key came out 4.8 times wider than tall, too small to read at page width; `render.mjs` warns above 2.2:1.
- **Left to right only for a short pipeline** (five steps or fewer) with no key.
- **Wider label wrapping**, in the front matter: `config: flowchart: wrappingWidth: 260`. The default wraps a one-line description into four or five lines.
- **The key last**: an invisible link from a bottom element to the key subgraph (`calendar ~~~ key`) puts it under the diagram; otherwise the layout may put it first, where the reader starts (diagram.lead-the-eye).
- **A quiet key and boundary**: `style key fill:#ffffff,stroke:#aaaaaa,stroke-dasharray:4 3`; a system boundary subgraph with a pale fill (`style booking fill:#f4f8fc,stroke:#438dd5`).

## 1. System context (always the first diagram)

```mermaid
---
title: System context diagram for NAME
config:
  flowchart:
    wrappingWidth: 260
---
flowchart TB
  user(["<b>USER ROLE</b><br/>[Person]<br/>WHAT THEY DO WITH IT"]):::person
  sys["<b>NAME</b><br/>[Software system]<br/>WHAT IT DOES, IN ONE LINE"]:::system
  ext["<b>OTHER SYSTEM</b><br/>[External system]<br/>WHAT IT DOES"]:::external
  user -->|"VERB PHRASE: what the user does with it"| sys
  sys -->|"VERB PHRASE: what it asks of or sends to it"| ext
  subgraph key[Key]
    k1(["Person"]):::person
    k2["System described here"]:::system
    k3["System outside your control"]:::external
  end
  ext ~~~ key
  style key fill:#ffffff,stroke:#aaaaaa,stroke-dasharray:4 3
  classDef person fill:#08427b,color:#fff,stroke:#052e56
  classDef system fill:#1168bd,color:#fff,stroke:#0b4884
  classDef external fill:#8a8a8a,color:#fff,stroke:#5c5c5c
```
*Figure 1. CAPTION: the one thing to take away.*

## 2. Containers (when the reader needs to see what runs)

```mermaid
---
title: Container diagram for NAME
config:
  flowchart:
    wrappingWidth: 260
---
flowchart TB
  user(["<b>USER ROLE</b><br/>[Person]<br/>WHAT THEY DO"]):::person
  subgraph sysb[NAME]
    app["<b>APP</b><br/>[Container: TECHNOLOGY]<br/>WHAT IT DOES"]:::container
    store[("<b>STORE</b><br/>[Container: TECHNOLOGY]<br/>WHAT IT HOLDS")]:::container
  end
  ext["<b>OTHER SYSTEM</b><br/>[External system]<br/>WHAT IT DOES"]:::external
  user -->|"uses it over PROTOCOL to DO WHAT"| app
  app -->|"VERB PHRASE (PROTOCOL)"| store
  app -->|"VERB PHRASE (PROTOCOL)"| ext
  subgraph key[Key]
    k1(["Person"]):::person
    k2["Container inside NAME"]:::container
    k3["System outside your control"]:::external
  end
  ext ~~~ key
  style key fill:#ffffff,stroke:#aaaaaa,stroke-dasharray:4 3
  style sysb fill:#f4f8fc,stroke:#438dd5
  classDef person fill:#08427b,color:#fff,stroke:#052e56
  classDef container fill:#438dd5,color:#fff,stroke:#2e6295
  classDef external fill:#8a8a8a,color:#fff,stroke:#5c5c5c
```
*Figure 2. CAPTION.*

## 3. One flow, step by step (only for a flow that is risky or easy to get wrong)

```mermaid
---
title: FLOW NAME, step by step
---
sequenceDiagram
  autonumber
  actor U as USER ROLE
  participant A as APP
  participant E as OTHER SYSTEM
  U->>A: WHAT THE USER DOES
  A->>E: WHAT THE APP ASKS
  E-->>A: WHAT COMES BACK
  A-->>U: WHAT THE USER SEES
```
*Figure 3. CAPTION: name the step that matters, by its number.*
