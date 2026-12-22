from typing import Callable, Dict, List


class MailDown(Exception):
    pass


class Confirmations:
    """Emails guests their bookings, keeping what could not be sent for the next try."""

    def __init__(self, send: Callable[[str, str], None]):
        self._send = send
        self._waiting: List[Dict] = []

    def confirm(self, booking: Dict) -> int:
        """Sends this confirmation and any still waiting; returns how many are left."""
        self._waiting.append(booking)
        return self.flush()

    def flush(self) -> int:
        while self._waiting:
            booking = self._waiting[0]
            try:
                self._send(booking["email"], _text(booking))
            except MailDown:
                break
            self._waiting.pop(0)
        return len(self._waiting)


def _text(booking: Dict) -> str:
    return f"{booking['guest']}, your table for {booking['party']} is booked for {booking['slot']}."
