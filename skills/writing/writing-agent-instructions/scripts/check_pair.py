#!/usr/bin/env python3
"""Check that AGENTS.md and CLAUDE.md in one directory are byte-identical.

    python3 check_pair.py [directory]

Prints "identical" and exits 0 when the two files hold the same bytes. Prints the
first line that differs and exits 1 when they do not. Exits 2 with a message when
either file cannot be read. The directory is the current one when left out. Reads
the two files and writes nothing.
"""

import os
import sys

PAIR = ("AGENTS.md", "CLAUDE.md")


def first_difference(first: bytes, second: bytes) -> int:
    """Return the 1-based number of the first line that differs, or 0 for none."""
    if first == second:
        return 0
    first_lines = first.split(b"\n")
    second_lines = second.split(b"\n")
    for number, (one, other) in enumerate(zip(first_lines, second_lines), start=1):
        if one != other:
            return number
    return min(len(first_lines), len(second_lines)) + 1


def main(arguments: list) -> int:
    if len(arguments) > 1:
        print("usage: check_pair.py [directory]", file=sys.stderr)
        return 2
    directory = arguments[0] if arguments else "."
    contents = []
    for name in PAIR:
        try:
            with open(os.path.join(directory, name), "rb") as rules:
                contents.append(rules.read())
        except OSError as error:
            print(f"cannot read {name}: {error.strerror}", file=sys.stderr)
            return 2
    line = first_difference(contents[0], contents[1])
    if line:
        print(f"{PAIR[0]} and {PAIR[1]} differ at line {line}")
        return 1
    print("identical")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
