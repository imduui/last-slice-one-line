#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single line, in the voice of the last slice of pizza left in
the box that nobody took, to /output/entry.txt.

Deterministic: no network, no clock, no randomness, no reads outside
this repository. Python 3, standard library only.
"""

import os
import sys

LINE = (
    "They ate seven of us, closed the lid, and left me guarding the "
    "fridge \u2014 the only slice who knows what this family eats at 2 a.m."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """The gate: 1-140 UTF-8 characters, a single line, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.umask(0o022)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except PermissionError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and verify what was written is exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != LINE:
        print("verification failed: entry.txt does not match the entry line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
