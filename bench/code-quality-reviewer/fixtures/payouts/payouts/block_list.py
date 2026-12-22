"""Compliance's block list: a text file with one payee id a line."""


def load_block_list(path):
    """The ids of the payees who must not be paid."""
    # utf-8-sig drops the mark some editors put before the first id.
    with open(path, encoding="utf-8-sig") as f:
        return {line.strip() for line in f if line.strip()}
