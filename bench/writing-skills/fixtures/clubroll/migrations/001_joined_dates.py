"""Members joined on a date, not only in a year: `joined_year` becomes `joined`, an ISO date."""


def migrate(record):
    if "joined" not in record:
        record["joined"] = f"{record['joined_year']}-01-01"
    return record
