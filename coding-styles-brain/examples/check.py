#!/usr/bin/env python3
"""Run every example in this folder; each asserts the difference its card names. Exit 1 if any fails."""
import pathlib, subprocess, sys
here = pathlib.Path(__file__).resolve().parent; bad = 0
files = sorted(f for f in here.glob("*.py") if f.name != "check.py")
for f in files:
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, timeout=120)
    last = (r.stdout.strip().splitlines() or [""])[-1]
    print(("PASS " if r.returncode == 0 else "FAIL ") + f.stem + (": " + last if r.returncode == 0 else ": " + r.stderr.strip()[-300:]))
    bad += r.returncode != 0
print(f"{len(files) - bad} of {len(files)} examples pass"); sys.exit(1 if bad else 0)
