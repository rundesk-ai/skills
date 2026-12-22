from datetime import datetime

from .models import Line


def carrick_board(line: Line, now: datetime) -> str:
    """The departures screen on the mainland."""
    rows = [
        sailing
        for sailing in line.sailings.values()
        if sailing.origin == "Carrick" and sailing.departs.date() == now.date() and sailing.departs >= now
    ]
    lines = ["To Innis"]
    for sailing in sorted(rows, key=lambda s: s.departs):
        lines.append(f"{sailing.departs:%H:%M}  {sailing.ship:<12}{sailing.status}")
    if not rows:
        lines.append("No more sailings today")
    return "\n".join(lines)


def innis_board(line: Line, now: datetime) -> str:
    """The departures screen on the island."""
    later = [
        s
        for s in line.sailings.values()
        if s.origin == "Innis" and s.departs >= now and s.departs.date() == now.date()
    ]
    if not later:
        return "To Carrick\nNo more sailings today"
    later.sort(key=lambda s: s.departs)
    rows = [f"{s.departs:%H:%M}  {s.ship:<12}{s.status}" for s in later]
    return "\n".join(["To Carrick", *rows])
