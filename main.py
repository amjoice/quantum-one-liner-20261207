#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry, final draft.

Writes one funny line, at most 280 characters, to /output/entry.txt.
A quantum computer lives in superposition until it is looked at, then
commits to the worst option out of spite. Same line on every run.
"""

import os

LINE = "I live in superposition until you look at me — then I commit to the worst option, out of spite."


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
