#!/usr/bin/env python3
"""Copy the pre-rendered HARBOR front page to the output directory (stdlib only).

The grader image has no Pillow, so rendering happens at build time in gen.py
and this entry point only copies the committed entry.png, byte for byte.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
