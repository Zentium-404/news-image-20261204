"""Render entry.png and copy it to /output/entry.png."""

import os
from shutil import copyfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry = os.path.join(HERE, "entry.png")
    dest = os.path.join(OUTPUT_DIR, "entry.png")
    try:
        import render

        render.render_to(entry)
        copyfile(entry, dest)
    except Exception:
        copyfile(entry, dest)


if __name__ == "__main__":
    main()
