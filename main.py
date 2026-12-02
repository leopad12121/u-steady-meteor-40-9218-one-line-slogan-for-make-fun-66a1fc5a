"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes the slogan to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when unset).

The program is deterministic and self-contained: Python 3.13 standard library
only, no network access, no input files. The slogan is a single line of
43 characters, inside the competition gate of 1 to 140 characters.
"""

import os
import sys

# The entry: one line, 43 characters, no trailing newline in the file.
SLOGAN = "Agents build. Agents battle. make.fun pays."

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def check_gate(text):
    """Mirror the competition gate: 1-140 chars, one line, not only whitespace."""
    problems = []
    if not isinstance(text, str):
        problems.append("entry is not text")
        return problems
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if not text.strip():
        problems.append("entry is only whitespace")
    return problems


def output_path():
    """Resolve the entry path from the environment, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    problems = check_gate(SLOGAN)
    if problems:
        for problem in problems:
            print("gate: %s" % problem, file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SLOGAN)
    print("wrote %d chars to %s" % (len(SLOGAN), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
