#!/usr/bin/env python3
"""Count the words in release notes, leaving out headings and markdown marks.

    python3 count_words.py <notes.md> [limit]

Prints "<n> words" and exits 0 when the count is at or under the limit, which is
150 when left out. Prints "<n> words, <k> over the limit of <limit>" and exits 1
when it is over. Exits 2 with a message when the file cannot be read or the limit
is not a whole number above zero. Reads the one file and writes nothing.
"""

import re
import sys

DEFAULT_LIMIT = 150
QUOTE_MARK = re.compile(r"^\s*(?:>\s?)+")
LIST_MARK = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")


def count_words(text: str) -> int:
    """Return the words a reader reads: no heading lines, list, quote or bold marks."""
    total = 0
    for raw_line in text.splitlines():
        line = QUOTE_MARK.sub("", raw_line)
        if line.lstrip().startswith("#"):
            continue
        line = LIST_MARK.sub("", line).replace("**", "")
        total += len(line.split())
    return total


def main(arguments: list) -> int:
    if len(arguments) not in (1, 2):
        print("usage: count_words.py <notes.md> [limit]", file=sys.stderr)
        return 2
    limit = DEFAULT_LIMIT
    if len(arguments) == 2:
        if not arguments[1].isdigit() or int(arguments[1]) == 0:
            print(f"limit is not a whole number above zero: {arguments[1]}", file=sys.stderr)
            return 2
        limit = int(arguments[1])
    try:
        with open(arguments[0], encoding="utf-8") as notes:
            words = count_words(notes.read())
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read {arguments[0]}: {error}", file=sys.stderr)
        return 2
    if words > limit:
        print(f"{words} words, {words - limit} over the limit of {limit}")
        return 1
    print(f"{words} words")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
