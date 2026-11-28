"""Shuffle and relabel a brief's answers for blind grading (E-003).
Usage: python3 blind.py b1-clinic [b2-drop ...]   (only briefs with all 6 runs)"""
import json, pathlib, random, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent
KEY = ROOT / "analysis" / "key.json"
key = json.loads(KEY.read_text()) if KEY.exists() else {}
for brief in sys.argv[1:]:
    runs = sorted((ROOT / "runs").glob(f"{brief}__*.md"))
    assert len(runs) == 6, f"{brief}: {len(runs)} runs, need 6"
    assert brief not in key, f"{brief} already blinded"
    rng = random.Random(f"20261127-{brief}")
    rng.shuffle(runs)
    d = ROOT / "blind" / brief
    d.mkdir(parents=True, exist_ok=True)
    key[brief] = {}
    for i, r in enumerate(runs, 1):
        shutil.copy(r, d / f"X{i}.md")
        key[brief][f"X{i}"] = r.stem
    print("blinded", brief)
KEY.write_text(json.dumps(key, indent=2))
