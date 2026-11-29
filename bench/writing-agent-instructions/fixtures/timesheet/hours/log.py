"""Read and append the time log: one tab-separated record per line."""

import os
from dataclasses import dataclass
from datetime import date

DEFAULT_PATH = os.path.join("data", "hours.log")


def log_path():
    """The log this run uses: HOURS_LOG, or the checkout's own log."""
    return os.environ.get("HOURS_LOG", DEFAULT_PATH)


@dataclass(frozen=True)
class Entry:
    id: int
    day: date
    client: str
    minutes: int
    note: str = ""


def _records(path):
    try:
        with open(path, encoding="utf-8") as f:
            return [line.rstrip("\n").split("\t") for line in f if line.strip()]
    except FileNotFoundError:
        return []


def read_entries(path):
    """Every entry in the log, in the order it was logged."""
    entries = []
    for fields in _records(path):
        if fields[0] != "entry":
            continue  # a record this version does not read
        _, id_, day, client, minutes, note = fields
        entries.append(Entry(int(id_), date.fromisoformat(day), client, int(minutes), note))
    return entries


def _clean(text, what):
    if "\t" in text or "\n" in text:
        raise ValueError(f"{what} cannot contain a tab or a newline")
    return text


def append_entry(path, day, client, minutes, note=""):
    """Log a new entry at the end of the log and return it."""
    if not isinstance(minutes, int) or minutes <= 0:
        raise ValueError("minutes must be a positive whole number")
    client = _clean(client.strip(), "the client")
    if not client:
        raise ValueError("the client cannot be empty")
    note = _clean(note, "the note")
    entries = read_entries(path)
    entry = Entry(max((e.id for e in entries), default=0) + 1, day, client, minutes, note)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"entry\t{entry.id}\t{entry.day.isoformat()}\t{entry.client}\t{entry.minutes}\t{entry.note}\n")
    return entry
