#!/usr/bin/env python3
"""E-084 detectors: count, in an answer's Python code, the habit each task's card warns against. Code is the answer's
```python blocks (or the whole answer if it has none); blocks that do not parse are skipped and reported.
  silent_fallbacks  dict .get() calls with a default, plus except handlers that neither raise nor re-raise
  call_assertions   assert_called*, assert_has_calls, assert_any_call, assert_not_called, .call_args, .call_count
  bool_flags        parameters whose default is True or False
  inner_clients     SMTP/SMTP_SSL clients constructed inside non-test functions, plus uses of patch()"""
import ast, re, sys

def blocks(text):
    bs = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    return bs or [text]

def trees(text):
    out, bad = [], 0
    for b in blocks(text):
        try: out.append(ast.parse(b))
        except SyntaxError: bad += 1
    return out, bad

def silent_fallbacks(ts):
    n = 0
    for t in ts:
        for node in ast.walk(t):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get" and len(node.args) >= 2: n += 1
            if isinstance(node, ast.ExceptHandler) and not any(isinstance(x, ast.Raise) for x in ast.walk(node)): n += 1
    return n

def call_assertions(ts):
    n = 0
    for t in ts:
        for node in ast.walk(t):
            if isinstance(node, ast.Attribute) and (node.attr.startswith("assert_called") or node.attr in
                    ("assert_has_calls", "assert_any_call", "assert_not_called", "call_args", "call_count", "call_args_list")): n += 1
    return n

def bool_flags(ts):
    n = 0
    for t in ts:
        for node in ast.walk(t):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("test"):
                for d in node.args.defaults + [d for d in node.args.kw_defaults if d is not None]:
                    if isinstance(d, ast.Constant) and isinstance(d.value, bool): n += 1
    return n

def inner_clients(ts):
    n = 0
    for t in ts:
        for node in ast.walk(t):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("test"):
                for c in ast.walk(node):
                    if isinstance(c, ast.Call):
                        name = c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")
                        if name in ("SMTP", "SMTP_SSL"): n += 1
            if isinstance(node, ast.Call):
                name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                if name in ("patch", "setattr") and not (isinstance(node.func, ast.Attribute) and node.func.attr == "setattr"
                                                         and getattr(node.func.value, "id", "") != "monkeypatch"): n += 1
    return n

def count(detector, text):
    ts, bad = trees(text)
    return globals()[detector](ts), bad

if __name__ == "__main__":
    print(count(sys.argv[1], open(sys.argv[2]).read()))
