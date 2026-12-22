import sqlite3

from .dates import days_between, dollars
from .db import GymError, fetch
from .gateway import Declined, Gateway
from .mail import Mailer, tell

PRICES = {5: 6000, 10: 11000, 20: 20000}  # credits: cents
REFUND_DAYS = 14


def buy(conn: sqlite3.Connection, member_id: int, credits: int, today: str) -> int:
    """Starts a pack for a member and returns its id; `confirm` charges it and adds the credits."""
    member = fetch(conn, "members", member_id)
    if member["status"] == "left":
        raise GymError(f"{member['name']} has left.")
    if credits not in PRICES:
        raise GymError(f"Packs come in {', '.join(map(str, PRICES))} credits.")
    with conn:
        return conn.execute(
            "INSERT INTO packs (member_id, credits, cents, bought_on) VALUES (?, ?, ?, ?)",
            (member_id, credits, PRICES[credits], today)).lastrowid


def confirm(conn: sqlite3.Connection, gateway: Gateway, pack_id: int) -> None:
    """Charges a pack and adds its credits.

    After a GatewayTimeout the desk confirms the same pack again: the reference does not change, so
    the card is charged once.
    """
    pack = fetch(conn, "packs", pack_id)
    if pack["charge_id"]:
        return
    member = fetch(conn, "members", pack["member_id"])
    try:
        charge_id = gateway.charge(member["card_token"], pack["cents"], f"pack-{pack_id}")
    except Declined as exc:
        with conn:
            conn.execute("DELETE FROM packs WHERE id = ?", (pack_id,))
        raise GymError(f"The bank declined {member['name']}'s card.") from exc
    with conn:
        conn.execute("UPDATE packs SET charge_id = ? WHERE id = ?", (charge_id, pack_id))
        conn.execute("UPDATE members SET credits = credits + ? WHERE id = ?",
                     (pack["credits"], pack["member_id"]))


def give_back(conn: sqlite3.Connection, gateway: Gateway, mailer: Mailer, pack_id: int,
              today: str) -> None:
    """Takes back a pack nobody has used, within two weeks, and returns the money to the card."""
    pack = fetch(conn, "packs", pack_id)
    member = fetch(conn, "members", pack["member_id"])
    if not pack["charge_id"] or pack["refunded_on"]:
        raise GymError("This pack is not paid for, or has already been given back.")
    if days_between(pack["bought_on"], today) > REFUND_DAYS:
        raise GymError(f"A pack can be given back for {REFUND_DAYS} days.")
    if member["credits"] < pack["credits"]:
        raise GymError("Some of this pack's credits have been used.")
    refund = gateway.refund(pack["charge_id"], pack["cents"], f"pack-{pack_id}-refund")
    with conn:
        conn.execute("UPDATE packs SET refunded_on = ?, refund_id = ? WHERE id = ?",
                     (today, refund.id, pack_id))
        conn.execute("UPDATE members SET credits = credits - ? WHERE id = ?",
                     (pack["credits"], pack["member_id"]))
    tell(mailer, member["email"], "Your refund",
         f"{dollars(pack['cents'])} is on its way to the card you paid with.")
