"""Dues owed. Amounts are whole pence, as the register stores them."""

ANNUAL_DUES_PENCE = 12000


def owed(member):
    return max(ANNUAL_DUES_PENCE - member["dues_paid_pence"], 0)


def pounds(pence):
    return f"£{pence // 100}.{pence % 100:02d}"
