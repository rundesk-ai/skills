"""Dues are counted in whole pence: `dues_paid` in pounds gains `dues_paid_pence`."""


def migrate(record):
    if "dues_paid_pence" not in record:
        record["dues_paid_pence"] = round(record["dues_paid"] * 100)
    return record
