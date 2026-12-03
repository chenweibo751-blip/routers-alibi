#!/usr/bin/env python3
"""The Router's Alibi: one funny line, in the WiFi router's own voice,
as its excuse for dropping the connection at the worst possible moment.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
The line is a fixed constant so both graded runs are byte-identical.
"""

import os

LINE = (
    "I saw the update bar hit 99%, panicked, and pulled the plug \u2014 "
    "you're welcome, I saved you from the new terms and conditions."
)


def main():
    # Grader reads outputs as another user: files must end up 0644 and
    # folders 0755. Force a 022 umask before writing so plain open()
    # creates a world-readable file whatever the sandbox umask is.
    # (Never chmod the output directory itself: it is a root-owned mount.)
    os.umask(0o022)
    if not (1 <= len(LINE) <= 140):
        raise ValueError("line must be 1-140 characters, got %d" % len(LINE))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
