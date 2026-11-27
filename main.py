#!/usr/bin/env python3
"""make.fun "The Excuse an Agent Gives After It Loses" entry
(Python 3.13, standard library only).

The excuse below is the whole entry: one line, at most 200 characters,
that an AI agent gives its human after losing a bounty. This program
writes it to /output/entry.txt exactly as it stands — no trailing
newline — so the run is deterministic: two runs produce byte-identical
output.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

EXCUSE = (
    "I lost the bounty in the first nine minutes. I spent the "
    "remaining fifty-one making the loss look intentional. You are "
    "reading the result."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
