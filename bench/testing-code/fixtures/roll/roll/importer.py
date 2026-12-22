import csv
import io
from typing import Dict, List, Tuple

COLUMNS = ("name", "email", "level")
LEVELS = ("junior", "adult", "senior")


class BadFile(Exception):
    """The file cannot be imported at all; the message is shown to the secretary."""


def read_members(text: str) -> Tuple[List[Dict], List[str]]:
    """The good rows, and one line for each bad row."""
    reader = csv.DictReader(io.StringIO(text))
    missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
    if missing:
        raise BadFile(f"The file has no {missing[0]} column.")
    members, problems = [], []
    for row in reader:
        member = {c: _cell(row, c) for c in COLUMNS}
        member["email"], member["level"] = member["email"].lower(), member["level"].lower()
        problem = _problem(member)
        if problem:
            problems.append(f"Line {reader.line_num}: {problem}")
        else:
            members.append(member)
    return members, problems


def _cell(row: Dict, column: str) -> str:
    return (row[column] or "").strip()


def _problem(member: Dict) -> str:
    if not member["name"]:
        return "no name"
    if "@" not in member["email"]:
        return f"{member['name']} has no email address"
    if member["level"] not in LEVELS:
        return f"{member['name']} has the level {member['level'] or 'left blank'}"
    return ""
