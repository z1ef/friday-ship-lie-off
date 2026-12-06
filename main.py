#!/usr/bin/env python3
"""The Friday Ship Lie-Off — entry program.

Writes the one-line lie to the output file the grader reads.
The line is fixed and deterministic: the same bytes on every run.
"""

import os

LINE = "Nobody deploys on Friday, so if I deploy on Friday, nobody will notice — that's just logic."


def main():
    # The gate allows 1-140 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line violates the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
