#!/usr/bin/env python3
"""Check Mermaid diagrams against the diagrams brain's rules (diagram.* cards). Standard library only.

  python3 check.py FILE.md|FILE.mmd [...]
Prints one line per finding, ERROR or WARN, with the rule and the card it comes from; exits 1 if any ERROR.
Flowcharts get every rule; sequence diagrams get the title, size and numbering rules; other types are skipped.

Rules (card in brackets; [inferred] marks this checker's own thresholds, not the sources'):
  title       a title in the front matter, of at least 3 words, naming type and scope        [label-every-box-and-line]
  direction   the reading direction declared (flowchart LR / TB / ...)                         [lead-the-eye, mermaid-in-practice]
  edge-label  every arrow outside the key carries a label                                      [label-every-box-and-line]
  vague-label a one-word label such as "uses" or "calls" (WARN: say what flows)               [label-every-box-and-line]
  two-way     no two-headed arrows; A->B and B->A both present is a WARN                       [lead-the-eye]
  size        more than 12 elements outside the key is an ERROR, more than 9 a WARN [inferred] [one-point-per-picture]
  key         colours (classDef) or dashed/thick lines need a subgraph titled Key or Legend    [label-every-box-and-line]
  describe    an element label with no second line (type and responsibility) (WARN)           [label-every-box-and-line]
  long-name   an element name over 40 characters (WARN) [inferred]                             [mermaid-in-practice]
  orphan      an element with no arrows outside the key (WARN)                                 [one-point-per-picture]
  caption     in .md files, a line starting "Figure" or "*Figure" within 3 lines after the block [one-point-per-picture]
  same-names  in .md files, one id shown under two different names across diagrams (WARN)     [a-set-of-diagrams]
  start-wide  in .md files with several diagrams, the first is not a context diagram (WARN)   [pick-the-level, a-set-of-diagrams]
  numbered    a sequence diagram without autonumber (WARN)                                     [pick-the-level: dynamic diagrams]
"""
import re, sys
from pathlib import Path

VAGUE = {"uses", "use", "calls", "call", "data", "talks", "connects", "sends", "reads", "writes", "requests", "http", "api", "link", "flow"}
ARROW = re.compile(r"""
    (?P<two><)?                                   # two-headed start
    (?:
      --\s*(?P<lab1>[^-|>][^|>]*?)\s*-->          # A -- text --> B
     |==\s*(?P<lab2>[^=|>][^|>]*?)\s*==>          # A == text ==> B
     |-\.\s*(?P<lab3>[^.|>][^|>]*?)\s*\.->        # A -. text .-> B
     |(?P<plain>-{2,}>|={2,}>|-\.+->|-{3,}|={3,}) # A --> B, A ==> B, A -.-> B, A --- B
    )
    (?:\|(?P<lab4>[^|]*)\|)?                      # -->|text|
""", re.X)
OPEN = r"(?:\(\[|\[\(|\[\[|\(\(|\[/|\[\\|\{\{|[\[\(\{>])"
CLOSE = r"(?:\]\)|\)\]|\]\]|\)\)|/\]|\\\]|\}\}|[\]\)\}])"
ID_AT = re.compile(r'\s*(?P<id>[A-Za-z_][\w-]*)(?:\s*' + OPEN + r'\s*(?:"(?P<q>[^"]*)"|(?P<u>[^"\]\)\}]*?))\s*' + CLOSE + r')?(?::::\w+)?\s*')
STRUCT = re.compile(r"^\s*(classDef|class|style|linkStyle|click|direction|%%|end\b|subgraph\b|accTitle|accDescr)")


def blocks(path):
    text = Path(path).read_text()
    if path.endswith(".mmd"):
        return [(text, 1, None)], text
    out = []
    for m in re.finditer(r"```mermaid\n(.*?)```", text, re.S):
        line = text[:m.start()].count("\n") + 1
        after = text[m.end():].lstrip("\n").splitlines()[:3]
        out.append((m.group(1), line, after))
    return out, text


def split_front(src):
    m = re.match(r"\s*---\n(.*?)\n---\n", src, re.S)
    front, body = (m.group(1), src[m.end():]) if m else ("", src)
    title = re.search(r"^title:\s*(.+)$", front, re.M)
    return (title.group(1).strip().strip('"\'') if title else ""), body


def label_text(raw):
    t = re.sub(r"<br\s*/?>", "\n", raw or "")
    t = re.sub(r"<[^>]+>", "", t).replace("**", "").replace('"', "").strip()
    return t


def parse_flowchart(body):
    lines = body.splitlines()
    header = next((l.strip() for l in lines if l.strip() and not l.strip().startswith("%%")), "")
    nodes, edges, key_nodes, in_key, depth, styled = {}, [], set(), False, 0, False
    for raw in lines[1:]:
        l = raw.strip()
        if not l or l.startswith("%%"):
            continue
        if l.startswith("subgraph"):
            depth += 1
            if re.search(r"\b(key|legend)\b", l, re.I):
                in_key, key_depth = True, depth
            continue
        if l == "end":
            if in_key and depth == key_depth:
                in_key = False
            depth -= 1
            continue
        if l.startswith("classDef"):
            styled = True
        if STRUCT.match(l):
            continue
        if ":::" in l:
            styled = True
        # walk "A[..] -->|x| B[..] --> C" left to right
        pos, prev = 0, None
        while pos < len(l):
            m = ID_AT.match(l, pos)
            if not m or not m.group("id"):
                break
            nid = m.group("id")
            if nid == "end":
                break
            lab = m.group("q") if m.group("q") is not None else m.group("u")
            if lab is not None and nodes.get(nid) is None:
                nodes[nid] = label_text(lab)
            nodes.setdefault(nid, None)
            if in_key:
                key_nodes.add(nid)
            if prev is not None:
                prev_edge["dst"] = nid
                edges.append(prev_edge)
            pos = m.end()
            a = ARROW.match(l, pos)
            if not a:
                break
            lab = next((a.group(g) for g in ("lab1", "lab2", "lab3", "lab4") if a.group(g)), None)
            dotted_or_thick = "." in a.group(0) or "=" in a.group(0)
            if dotted_or_thick:
                styled = True
            prev_edge = {"src": nid, "label": label_text(lab) if lab else "", "two": bool(a.group("two")), "in_key": in_key}
            prev = nid
            pos = a.end()
    return header, nodes, edges, key_nodes, styled


def check_flowchart(title, body, where, find):
    header, nodes, edges, key_nodes, styled = parse_flowchart(body)
    if not re.match(r"(flowchart|graph)\s+(LR|RL|TB|TD|BT)\b", header):
        find("ERROR", where, "direction", "declare the reading direction on the first line, e.g. 'flowchart LR'")
    main = {n: lab for n, lab in nodes.items() if n not in key_nodes}
    for e in edges:
        if e["in_key"]:
            continue
        if e["two"]:
            find("ERROR", where, "two-way", f"{e['src']} <-> {e['dst']}: split into two one-way arrows, each labelled")
        if not e["label"]:
            find("ERROR", where, "edge-label", f"{e['src']} -> {e['dst']} has no label: say what flows or what depends")
        elif e["label"].lower().strip(".") in VAGUE:
            find("WARN", where, "vague-label", f"{e['src']} -> {e['dst']} is labelled '{e['label']}': say what flows")
    pairs = {(e["src"], e["dst"]) for e in edges if not e["in_key"]}
    for s, d in sorted(pairs):
        if (d, s) in pairs and s < d:
            find("WARN", where, "two-way", f"arrows run both ways between {s} and {d}; check the reading direction is still clear")
    n = len(main)
    if n > 12:
        find("ERROR", where, "size", f"{n} elements: more than a paragraph's worth; split into an overview and close-ups")
    elif n > 9:
        find("WARN", where, "size", f"{n} elements: consider splitting")
    if styled and not key_nodes:
        find("ERROR", where, "key", "colours or line styles are used but there is no subgraph titled Key or Legend")
    linked = {e["src"] for e in edges} | {e["dst"] for e in edges}
    for nid, lab in main.items():
        if lab is None:
            continue
        first = lab.split("\n")[0].strip()
        if "\n" not in lab:
            find("WARN", where, "describe", f"{nid} '{first}' has no second line giving its type and what it is responsible for")
        if len(first) > 40:
            find("WARN", where, "long-name", f"{nid} name is {len(first)} characters")
        if nid not in linked:
            find("WARN", where, "orphan", f"{nid} '{first}' has no arrows")
    return {nid: (lab or "").split("\n")[0].strip() for nid, lab in main.items() if lab}


def check_sequence(body, where, find):
    parts = set(re.findall(r"^\s*(?:participant|actor)\s+(\w+)", body, re.M))
    parts |= {p for m in re.finditer(r"^\s*(\w+)\s*-[->x)]+[+-]?\s*(\w+)\s*:", body, re.M) for p in m.groups()}
    if "autonumber" not in body:
        find("WARN", where, "numbered", "add 'autonumber' so the steps can be referred to in the text")
    if len(parts) > 8:
        find("WARN", where, "size", f"{len(parts)} participants; consider splitting the flow")


def check_file(path, find):
    bl, text = blocks(path)
    names = {}
    titles = []
    for i, (src, line, after) in enumerate(bl, 1):
        where = f"{path}:{line} diagram {i}"
        title, body = split_front(src)
        titles.append(title)
        if len(title.split()) < 3:
            find("ERROR", where, "title", "add a front-matter title of at least 3 words saying the diagram's type and scope")
        kind = next((l.strip().split()[0] for l in body.splitlines() if l.strip() and not l.strip().startswith("%%")), "")
        if kind in ("flowchart", "graph"):
            for nid, nm in check_flowchart(title, body, where, find).items():
                names.setdefault(nid, set()).add(nm)
        elif kind == "sequenceDiagram":
            check_sequence(body, where, find)
        if after is not None and not any(re.match(r"\s*[*_]*Figure\b", a) for a in after):
            find("ERROR", where, "caption", "put a caption under the diagram, starting 'Figure N.', saying what to take away")
    for nid, nms in names.items():
        if len(nms) > 1:
            find("WARN", path, "same-names", f"'{nid}' appears as {sorted(nms)}; use one name across the set")
    if len(bl) > 1 and "context" not in titles[0].lower():
        find("WARN", path, "start-wide", "the first diagram is not titled as a context diagram; start from the overview")


def main(argv):
    if not argv:
        print(__doc__); return 2
    findings = []
    find = lambda level, where, rule, msg: findings.append((level, where, rule, msg))
    for p in argv:
        check_file(p, find)
    for level, where, rule, msg in findings:
        print(f"{level:5} {where}: {rule}: {msg}")
    errors = sum(f[0] == "ERROR" for f in findings)
    print(f"{errors} error(s), {len(findings) - errors} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
