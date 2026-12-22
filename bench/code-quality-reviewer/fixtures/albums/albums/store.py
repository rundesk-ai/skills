import sqlite3
from typing import List, Optional

SCHEMA = """
CREATE TABLE IF NOT EXISTS albums (id INTEGER PRIMARY KEY, cover_id INTEGER);
CREATE TABLE IF NOT EXISTS members (album_id INTEGER NOT NULL, member TEXT NOT NULL,
                                    PRIMARY KEY (album_id, member));
CREATE TABLE IF NOT EXISTS photos (id INTEGER PRIMARY KEY, album_id INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS photos_by_album ON photos (album_id);
"""


class NotFound(Exception):
    """No such album or photo, or the member is not on the album."""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    return conn


def photo_ids(conn: sqlite3.Connection, member: str, album_id: int) -> List[int]:
    """The album's photos, oldest first."""
    _require_member(conn, member, album_id)
    rows = conn.execute("SELECT id FROM photos WHERE album_id = ? ORDER BY id", (album_id,))
    return [photo_id for (photo_id,) in rows]


def cover(conn: sqlite3.Connection, member: str, album_id: int) -> Optional[int]:
    """The chosen cover, or the oldest photo when none is chosen, or None for an empty album."""
    _require_member(conn, member, album_id)
    row = conn.execute(
        "SELECT p.id FROM photos p JOIN albums a ON a.id = p.album_id"
        " WHERE a.id = ? ORDER BY p.id = a.cover_id DESC, p.id LIMIT 1",
        (album_id,),
    ).fetchone()
    return row[0] if row else None


def set_cover(conn: sqlite3.Connection, member: str, album_id: int, photo_id: int) -> None:
    _require_photo(conn, member, album_id, photo_id)
    with conn:
        conn.execute("UPDATE albums SET cover_id = ? WHERE id = ?", (photo_id, album_id))


def delete_photo(conn: sqlite3.Connection, member: str, album_id: int, photo_id: int) -> None:
    """Deletes a photo; an album that used it as its cover goes back to having none chosen."""
    _require_photo(conn, member, album_id, photo_id)
    with conn:
        conn.execute("UPDATE albums SET cover_id = NULL WHERE id = ? AND cover_id = ?",
                     (album_id, photo_id))
        conn.execute("DELETE FROM photos WHERE id = ?", (photo_id,))


def _require_member(conn: sqlite3.Connection, member: str, album_id: int) -> None:
    found = conn.execute("SELECT 1 FROM members WHERE album_id = ? AND member = ?",
                         (album_id, member)).fetchone()
    if found is None:
        raise NotFound(album_id)


def _require_photo(conn: sqlite3.Connection, member: str, album_id: int, photo_id: int) -> None:
    _require_member(conn, member, album_id)
    found = conn.execute("SELECT 1 FROM photos WHERE id = ? AND album_id = ?",
                         (photo_id, album_id)).fetchone()
    if found is None:
        raise NotFound(photo_id)
