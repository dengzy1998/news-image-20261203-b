#!/usr/bin/env python3
"""Entry point for the Route B news image (make.fun news-image-20261203).

The image is rendered by render.py from the story ledger in stories.py and
shipped in this repository as entry.png. This program only copies that file
to the output directory the grader provides, so both graded runs write the
same bytes. Standard library only; no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
print("copied entry.png to", OUT)
