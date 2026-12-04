"""Write the short story to the output directory.

Entry for make.fun's "Cerita Pendek Terbaik untuk Animasi AI" bounty:
one original Indonesian short story, 929 characters, written to be
turned into an AI animation. The story is stored in story.txt (shipped
in this repository); this program only copies its exact bytes to
MAKEFUN_OUTPUT_DIR/entry.txt, so both graded runs write identical
bytes. Standard library only, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "story.txt")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.txt")


def main():
    # Both runs copy the same shipped file, so the output is identical
    # and stays at 929 characters, safely under the 1000-character cap.
    # Guard the bounty rule explicitly: the story must be 1-1000 chars.
    with open(SRC, encoding="utf-8") as f:
        text = f.read()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"story is {len(text)} characters, must be 1-1000")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
