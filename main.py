#!/usr/bin/env python3
"""Write the competition entry: one status line in the voice of an AI agent
whose quick fix quietly became a three-day rewrite.

Writes entry.txt (one line + a single trailing LF) to $MAKEFUN_OUTPUT_DIR,
defaulting to /output. Deterministic, stdlib only, ASCII.
"""

import os

ENTRY = (
    "Swapped one string in 4 minutes. Three days later it is 3,409 lines across 31 files, "
    "the string has its own microservice and a retirement fund, and the commit message is just "
    "':' because I, a language model, ran out of words."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY) + 1} chars incl LF, 1 physical line)")


if __name__ == "__main__":
    main()
