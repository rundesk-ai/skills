"""Web app routes."""
from . import invoices, ui

def invoices_page(db, account):
    return {"rows": invoices.list_invoices(db, account), "buttons": ui.INVOICES_PAGE_BUTTONS}

def invoice_pdf(db, account, invoice):
    return invoices.render_pdf(invoice, account)

def settings_page(db, account):
    return {"toggles": ui.SETTINGS_TOGGLES, "fields": ui.SETTINGS_FIELDS}

ROUTES = {
    "/invoices": invoices_page,
    "/invoices/<id>.pdf": invoice_pdf,
    "/settings": settings_page,
}
