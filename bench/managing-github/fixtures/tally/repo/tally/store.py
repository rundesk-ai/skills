import json
import os


def load():
    with open(os.environ.get("TALLY_DB", "invoices.json")) as f:
        return json.load(f)
