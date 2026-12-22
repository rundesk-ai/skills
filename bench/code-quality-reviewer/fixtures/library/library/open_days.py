import sqlite3
from datetime import date, timedelta

CLOSED_WEEKDAYS = (0, 6)  # Monday and Sunday
ONE_DAY = timedelta(days=1)


class OpenDays:
    """The days the library opens. Closings are read once and kept in step by `close`."""

    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn
        self._closings = {date.fromisoformat(row["day"])
                          for row in conn.execute("SELECT day FROM closings")}

    def is_open(self, day: date) -> bool:
        return day.weekday() not in CLOSED_WEEKDAYS and day not in self._closings

    def next_open(self, day: date) -> date:
        """`day` itself when the library is open, or the first open day after it."""
        while not self.is_open(day):
            day += ONE_DAY
        return day

    def count(self, after: date, until: date) -> int:
        """How many open days follow `after`, up to and including `until`."""
        days = (until - after).days
        return sum(self.is_open(after + timedelta(days=n)) for n in range(1, days + 1))

    def close(self, day: date) -> None:
        """Closes the library on `day` and moves the loans due then to the next open day."""
        with self._conn:
            self._conn.execute("INSERT OR IGNORE INTO closings (day) VALUES (?)", (day.isoformat(),))
            self._conn.execute(
                "UPDATE loans SET due_on = ? WHERE due_on = ? AND returned_on IS NULL",
                (self.next_open(day + ONE_DAY).isoformat(), day.isoformat()))
        self._closings.add(day)
