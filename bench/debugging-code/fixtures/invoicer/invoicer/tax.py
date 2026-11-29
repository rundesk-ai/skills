"""Line tax."""


def line_tax_cents(unit_cents, quantity, rate):
    """Return the tax on one invoice line, in cents.

    `rate` is the line's tax rate as written in the invoice file, for example "0.0825".
    """
    return round(unit_cents * quantity * float(rate))
