#!/usr/bin/env python3
"""news-image-20261205 entry: writes the front page to /output/entry.png.

The image is drawn at build time by render.py (PIL) and committed as
entry.png beside this file. At grade time this program only copies it,
using the standard library, so it needs no network and no third-party
package. Output is deterministic: the same bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    shutil.copyfile(SRC, OUT)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
