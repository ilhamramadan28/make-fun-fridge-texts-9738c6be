#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun bounty entry.

Writes one short line to entry.txt: the text a fridge would send
its owner at 3am.
"""

import os

LINE = "it's 3am and you're eating cold pizza in my light like a raccoon with a mortgage."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
