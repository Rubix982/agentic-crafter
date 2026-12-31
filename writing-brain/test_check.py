#!/usr/bin/env python3
"""Tests for check.py (run: python3 test_check.py). The labelled examples below are from the US plain-language guide
(public domain), so they run anywhere; the full calibration runs only where the saved sources are."""
import importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
C = load("check")
def flagged(text, check): return [f for f in C.findings(text, [check]) if f[0] == check]

# Labelled bad examples, verbatim from digital.gov's "Writing for understanding" and the GSA's archived guidelines.
HIDDEN = ["We conduct an analysis of the data.", "We are responsible for management of the program.",
          "Underground mine worker safety protection procedures development", "Draft laboratory animal rights protection regulations",
          "National Highway Traffic Safety Administration's automobile seat belt interlock rule"]
PASSIVE = ["The lake was polluted by the company.", "New regulations were proposed.",
           "The following information must be included in the application for it to be considered complete."]
LONG = ["If any member of the board retires, the company, at the discretion of the board, and after notice from the chairman of the board to all the members of the board at least 30 days before executing this option, may buy, and the retiring member must sell, the member's interest in the company."]
# Their "Say" versions, which the guide gives as the fix.
FIXED = ["We analyze data.", "We manage the program.", "The company polluted the lake.", "We proposed new regulations.",
         "Developing procedures to protect the safety of workers in underground mines", "The company may buy a retiring member's interest."]

def test_labelled_examples():
    for t in HIDDEN: assert flagged(t, "hidden-verbs"), t
    for t in PASSIVE: assert flagged(t, "passives"), t
    for t in LONG: assert flagged(t, "long-sentences"), t
    for t in FIXED:
        for ck in C.CHECKS: assert not flagged(t, ck), (ck, t)

def test_detectors():
    assert flagged("They took up the cudgels for him.", "stock-phrases")
    assert not flagged("We take the view that it works.", "stock-phrases")          # a bare "take" is not a phrase
    assert flagged("The CLI calls the API.", "acronyms")
    assert not flagged("The application programming interface (API) is small. The API is stable.", "acronyms")
    assert not flagged("Chapter XIV and part II.", "acronyms")                          # chapter numerals are not acronyms
    assert flagged("One; two; three.", "long-sentences")                                # a semicolon chain
    assert C.sentences("See Fig. 6, e.g. here. Next one.") == ["See Fig. 6, e.g. here.", "Next one."]

def test_levels_match_calibration():
    if not (HERE / "sources" / "orwell.txt").exists(): print("  (skipped: the saved sources are not on this machine)"); return
    out = load("calibrate").score()[0]
    assert {k: v["level"] for k, v in out.items()} == json.loads((HERE / "check_levels.json").read_text()), "run calibrate.py --write"

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"): fn(); print("ok", name)
