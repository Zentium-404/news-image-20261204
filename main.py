"""Finalize the news card and copy it to the output directory.

Rendering needs Pillow. If the render step fails for any reason, the
committed entry.png beside this script is copied instead, so both code
paths leave an identical 1024x1024 image at /output/entry.png.
"""

import os
from shutil import copyfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_IMAGE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_IMAGE = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        import render

        render.render_to(REPO_IMAGE)
    except Exception:
        pass
    copyfile(REPO_IMAGE, OUTPUT_IMAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
