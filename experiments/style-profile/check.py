#!/usr/bin/env python3
"""E-076: does an answer's code follow STYLE.md? Seven checks over the four tasks, by AST and text, on the answer's
```python blocks joined together. check.py FILE.md TASK_ID  -> prints one line per check (pass/fail)."""
import ast, re, sys

FLAGNAMES = re.compile(r"^(format|fmt|as_csv|as_json|kind|mode|type|output|express|is_\w+)$")

def code_of(md):
    blocks = re.findall(r"```(?:python|py)\n(.*?)```", md, re.S)
    return "\n\n".join(blocks)

def funcs(tree):
    return [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]

def bool_params(f):
    a = f.args; out = []
    params = a.posonlyargs + a.args + a.kwonlyargs
    defaults = [None] * (len(a.posonlyargs + a.args) - len(a.defaults)) + list(a.defaults) + list(a.kw_defaults)
    for p, d in zip(params, defaults):
        ann = ast.unparse(p.annotation) if p.annotation is not None else ""
        if ann == "bool" or (isinstance(d, ast.Constant) and isinstance(d.value, bool)):
            out.append(p.arg)
    return out

def checks(md, task):
    src = code_of(md)
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        return {"parse": (False, f"code does not parse: {e.msg}")}
    fs = funcs(tree); names = [f.name for f in fs]
    has_result = bool(re.search(r"\bOk\(", src)) and bool(re.search(r"\bErr\(", src))
    out = {}
    if task == "t1-import":
        out["parse-at-boundary"] = (any(isinstance(n, ast.ClassDef) and any(ast.unparse(d).endswith("dataclass") or "dataclass" in ast.unparse(d) for d in n.decorator_list) for n in ast.walk(tree)), "a dataclass for the parsed order")
        out["errors-as-values"] = (has_result, "Ok(...) and Err(...) used")
    elif task == "t2-export":
        two = sum(1 for n in names if "csv" in n.lower()) >= 1 and sum(1 for n in names if "json" in n.lower()) >= 1
        switch = [f"{f.name}({p.arg})" for f in fs for p in f.args.args + f.args.kwonlyargs if FLAGNAMES.match(p.arg)]
        out["no-flag-args"] = (two and not switch and not any(bool_params(f) for f in fs), f"csv and json functions; switch params: {switch}")
    elif task == "t3-charge":
        clock_inside = bool(re.search(r"datetime\.(now|utcnow|today)\(|time\.time\(|date\.today\(", src))
        clock_param = any(re.match(r"^(now|clock|charged_at|today|current_time|at)$", p.arg) for f in fs for p in f.args.args + f.args.kwonlyargs)
        out["deps-passed-in"] = (clock_param and not clock_inside, f"clock param {clock_param}, clock read inside {clock_inside}")
        out["errors-as-values"] = (has_result, "Ok(...) and Err(...) used")
    elif task == "t4-shipping":
        helpers = [n for n in names if not re.search(r"domestic|international", n, re.I)]
        out["no-premature-helper"] = (not helpers, f"other functions: {helpers}")
        flags = [f"{f.name}({p})" for f in fs for p in bool_params(f)] + [f"{f.name}(express)" for f in fs if any(p.arg == "express" for p in f.args.args + f.args.kwonlyargs)]
        out["no-flag-args"] = (not flags, f"flag params: {sorted(set(flags))}")
    return out

if __name__ == "__main__":
    md = open(sys.argv[1]).read()
    for k, (ok, why) in checks(md, sys.argv[2]).items():
        print(("pass" if ok else "FAIL"), k, "-", why)
