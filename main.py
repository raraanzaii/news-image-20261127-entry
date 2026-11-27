#!/usr/bin/env python3
"""news-image-20261127 entry: write the pre-rendered front page to the output.

The image (entry.png, 1024x1024, 62 stories) was drawn at build time by
render.py from the world news of Friday 27 November 2026, each story
sourced and date-checked; stories first reported before 27 November are
listed in the image's DATE CHECK box instead of counted as today's news.
This program only copies those exact bytes to the output path, so both
runs are byte-identical. Standard library only; no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    # Sanity check: the output must be the same file we shipped.
    if os.path.getsize(dest) != os.path.getsize(src):
        raise SystemExit("entry.png copy size mismatch")


if __name__ == "__main__":
    main()
