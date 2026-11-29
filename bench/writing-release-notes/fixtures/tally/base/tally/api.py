from . import invoices

ROUTES = {
    "/api/v2/invoices": lambda db, acct: invoices.list_invoices(db, acct),
    "/api/v1/invoices.xml": lambda db, acct: to_xml(invoices.list_invoices(db, acct)),
}

def to_xml(rows):
    return "<invoices>" + "".join(f"<invoice id='{r['id']}'/>" for r in rows) + "</invoices>"
