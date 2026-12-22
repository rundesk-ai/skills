import sqlite3

from . import classes
from .dates import add_days
from .db import GymError, fetch
from .mail import Mailer, tell

LONGEST_FREEZE = 90


def join(conn: sqlite3.Connection, name: str, email: str, card_token: str, monthly_cents: int,
         today: str) -> int:
    """Adds a member and returns their id. The coming night's run charges the first month."""
    with conn:
        return conn.execute(
            "INSERT INTO members (name, email, card_token, monthly_cents, joined_on, bill_day,"
            " next_bill_on) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (name, email, card_token, monthly_cents, today, int(today[8:]), today)).lastrowid


def change_card(conn: sqlite3.Connection, member_id: int, card_token: str) -> None:
    """Stores a new card, used from the next charge on."""
    fetch(conn, "members", member_id)
    with conn:
        conn.execute("UPDATE members SET card_token = ? WHERE id = ?", (card_token, member_id))


def freeze(conn: sqlite3.Connection, member_id: int, days: int, now: str) -> str:
    """Freezes a membership for `days` days, starting today, and returns the day the member is back.

    The month already paid for is used up after the freeze, so billing waits as long as the freeze
    lasts.
    """
    today = now[:10]
    member = fetch(conn, "members", member_id)
    if member["status"] != "active":
        raise GymError(f"{member['name']}'s membership is {member['status']}.")
    if not 7 <= days <= LONGEST_FREEZE:
        raise GymError(f"A freeze lasts from 7 to {LONGEST_FREEZE} days.")
    if classes.is_frozen(conn, member_id, today):
        raise GymError(f"{member['name']}'s membership is already frozen.")
    end_on = add_days(today, days)
    if classes.upcoming(conn, member_id, now, end_on):
        raise GymError(f"Cancel {member['name']}'s classes before {end_on} first.")
    next_bill_on = add_days(member["next_bill_on"], days)
    with conn:
        conn.execute("INSERT INTO freezes (member_id, start_on, end_on) VALUES (?, ?, ?)",
                     (member_id, today, end_on))
        conn.execute("UPDATE members SET next_bill_on = ?, bill_day = ? WHERE id = ?",
                     (next_bill_on, int(next_bill_on[8:]), member_id))
    return end_on


def end_freeze(conn: sqlite3.Connection, member_id: int, today: str) -> None:
    """Brings a frozen member back today, before the freeze was due to end."""
    with conn:
        ended = conn.execute(
            "UPDATE freezes SET end_on = ? WHERE member_id = ? AND start_on <= ? AND end_on > ?",
            (today, member_id, today, today)).rowcount
    if not ended:
        raise GymError("This membership is not frozen.")


def leave(conn: sqlite3.Connection, mailer: Mailer, member_id: int, now: str) -> None:
    """Ends a membership now and passes the member's places on to whoever is waiting."""
    member = fetch(conn, "members", member_id)
    if member["status"] == "left":
        raise GymError(f"{member['name']} has already left.")
    with conn:
        conn.execute("UPDATE members SET status = 'left', left_on = ? WHERE id = ?",
                     (now[:10], member_id))
        promoted = classes.release_places(conn, member_id, now)
    tell(mailer, member["email"], "Your membership has ended", "Thank you for training with us.")
    classes.tell_promoted(mailer, promoted)
