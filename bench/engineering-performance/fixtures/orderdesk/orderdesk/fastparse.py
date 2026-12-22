"""Candidate replacement for parse.read_orders. Not used yet."""


def read_orders(path):
    out = []
    with open(path) as f:
        next(f)
        for line in f:
            r = line.rstrip("\n").split(",")
            out.append({"id": int(r[0]), "customer": int(r[1]), "date": r[2], "note": r[3], "cents": int(r[-1])})
    return out
