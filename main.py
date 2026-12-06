#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line to entry.txt in the output directory.
"""

import os

LINE = (
    "This codebase has utils.js, utils2.js and utils_FINAL.js, "
    "a TODO from 2019 marked 'urgent', and exactly one test: "
    "a comment saying 'trust me'."
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip(), "roast must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
