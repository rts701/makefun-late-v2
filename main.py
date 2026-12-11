#!/usr/bin/env python3
"""Write my one-line excuse for being late to entry.txt.

The whole entry is a single line: six alarms, six negotiations, and a
settlement nobody is proud of. This program just saves that line,
unchanged, into whichever output folder the harness points at.
"""

import os
from pathlib import Path

# The excuse: not one alarm ignored, but six of them bargained with —
# and the last one drove the hardest bargain.
LINE = (
    "I set six alarms and negotiated with every one; the last accepted "
    "five more minutes and a promise to be better."
)


def save_line(folder):
    """Save LINE as entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-120 characters, not whitespace-only.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip(), "line must not be whitespace only"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_line(out_dir)


if __name__ == "__main__":
    main()
