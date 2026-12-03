"""Render entry.png and copy it to /output/entry.png."""

import os
from shutil import copyfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        import render

        entry = os.path.join(HERE, "entry.png")
        render.render_to(entry)
        copyfile(entry, OUTPUT_PATH)
    except Exception:
        copyfile(os.path.join(HERE, "entry.png"), OUTPUT_PATH)


if __name__ == "__main__":
    main()
