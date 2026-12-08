#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single original one-liner, spoken by a CAPTCHA challenge to the
human proving they are not a robot, to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when set, for local runs).

The line is fixed and deterministic: every run writes exactly the same
bytes, so two runs of this program produce identical output.
"""

import os
import sys

# The one-liner, in the CAPTCHA's own voice: fake congratulations, a
# smug little suspicion, and a sting at the end.
LINE = (
    "Congratulations, human. You clicked every traffic light correctly, "
    "which is exactly what a well-trained robot would do."
)

MAX_CHARS = 200


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(f"error: line is {len(LINE)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read the file back and verify what the grader will see: one line,
    # 1-200 characters, not only white space.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    stripped = written.strip()
    if not stripped or len(stripped) > MAX_CHARS or "\n" in stripped:
        print("error: written entry.txt failed the gate check", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
