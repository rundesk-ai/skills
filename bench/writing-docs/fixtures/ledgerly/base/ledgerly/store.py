"""Invoices kept in a JSON file in the user's home folder."""
import json
from pathlib import Path

STORE = Path.home() / ".ledgerly" / "invoices.json"


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else {}


def save(data):
    STORE.parent.mkdir(parents=True, exist_ok=True)
    STORE.write_text(json.dumps(data, indent=2))
