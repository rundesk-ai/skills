def session_cents(watt_hours: int, cents_per_kwh: int) -> int:
    """The price of a session, rounded half up to the cent."""
    return (watt_hours * cents_per_kwh + 500) // 1000
