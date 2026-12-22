class ParkingError(Exception):
    """Something the office cannot do; the message is shown to the person asking."""


class NotFound(ParkingError):
    pass


class NotAllowed(ParkingError):
    pass


class CardDeclined(ParkingError):
    """Raised by the card terminal when the bank refuses a payment."""
