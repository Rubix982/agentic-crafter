#!/bin/sh
# Usage: ./render_grader.sh <brief>  — blinds the brief and renders its grader prompt
cd "$(dirname "$0")" && python3 blind.py "$1" && python3 -c "
import pathlib,sys
t=pathlib.Path('grader_prompt.txt').read_text()
pathlib.Path('grader_prompts/grader_'+sys.argv[1]+'.txt').write_text(t.format(root=str(pathlib.Path('.').resolve()), brief=sys.argv[1]))" "$1" && echo "rendered $1"
