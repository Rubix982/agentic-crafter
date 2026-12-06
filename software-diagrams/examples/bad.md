# Planted faults: one per rule (validation for check.py)

```mermaid
flowchart
  a[Shop] --> b[Payments]
```
*Figure 1. fault: no title (title), no direction (direction), unlabelled arrow (edge-label), no second lines (describe).*

```mermaid
---
title: Container diagram for checkout
---
flowchart LR
  web["<b>Web</b><br/>[Container]<br/>Pages"] -->|uses| api["<b>API</b><br/>[Container]<br/>Orders"]
  api <-->|syncs orders| erp["<b>ERP</b><br/>[External]<br/>Accounts"]
```
*Figure 2. fault: a one-word label (vague-label) and a two-headed arrow (two-way).*

```mermaid
---
title: Container diagram for everything at once
---
flowchart LR
  n1["<b>A</b><br/>x"] -->|a to b| n2["<b>B</b><br/>x"]
  n2 -->|b to c| n3["<b>C</b><br/>x"]
  n3 -->|c to d| n4["<b>D</b><br/>x"]
  n4 -->|d to e| n5["<b>E</b><br/>x"]
  n5 -->|e to f| n6["<b>F</b><br/>x"]
  n6 -->|f to g| n7["<b>G</b><br/>x"]
  n7 -->|g to h| n8["<b>H</b><br/>x"]
  n8 -->|h to i| n9["<b>I</b><br/>x"]
  n9 -->|i to j| n10["<b>J</b><br/>x"]
  n10 -->|j to k| n11["<b>K</b><br/>x"]
  n11 -->|k to l| n12["<b>L</b><br/>x"]
  n12 -->|l to m| n13["<b>M</b><br/>x"]
```
*Figure 3. fault: 13 elements (size).*

```mermaid
---
title: Container diagram with colours
---
flowchart TB
  web["<b>Web</b><br/>[Container]<br/>Pages"]:::container -.->|"sends events to"| q["<b>Queue</b><br/>[Container]<br/>Events"]:::container
  lonely["<b>Lonely service</b><br/>[Container]<br/>Does nothing here"]:::container
  classDef container fill:#438dd5,color:#fff
```
*Figure 4. fault: colours and a dashed line with no key (key), an element with no arrows (orphan).*

```mermaid
---
title: System context diagram with a long name
---
flowchart LR
  web["<b>Web</b><br/>[Container]<br/>Pages"] -->|"calls the order service for prices"| svc["<b>The order management and fulfilment orchestration service</b><br/>[Container]<br/>Orders"]
```
No caption here. fault: missing caption (caption) and a 57-character name (long-name); id 'web' shown as 'Web' here and in figure 2, consistent.

```mermaid
---
title: Payment flow, step by step
---
sequenceDiagram
  participant A as App
  participant P as Payments
  A->>P: charge
```
*Figure 6. fault: no autonumber (numbered); first diagram is not a context diagram (start-wide); 'api' below reuses an id with another name (same-names).*

```mermaid
---
title: Container diagram again
---
flowchart LR
  api["<b>Order API</b><br/>[Container]<br/>Orders"] -->|"writes orders to"| db[("<b>DB</b><br/>[Container]<br/>Orders")]
```
*Figure 7. fault: 'api' was 'API' in figure 2 (same-names).*
