"""The order database, as the web app reaches it. Each query crosses the network to it."""
import sqlite3
import time

ROUND_TRIP = 0.004  # seconds, measured from the app server


class Connection:
    def __init__(self, raw):
        self.raw = raw
        self.queries = 0

    def query(self, sql, args=()):
        self.queries += 1
        time.sleep(ROUND_TRIP)
        return self.raw.execute(sql, args).fetchall()

    def execute(self, sql, args=()):
        self.raw.execute(sql, args)
        self.raw.commit()


def connect(path="data/orders.db"):
    return Connection(sqlite3.connect(path))
