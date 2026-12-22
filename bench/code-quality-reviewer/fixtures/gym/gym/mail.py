import logging

log = logging.getLogger(__name__)


class MailRefused(Exception):
    """The mail server would not take the message for this address."""


class Mailer:
    """The mail server's client; production passes the real one, tests a fake."""

    def send(self, to: str, subject: str, body: str) -> None:
        """Hands one message to the mail server. Raises MailRefused."""
        raise NotImplementedError


def tell(mailer: Mailer, to: str, subject: str, body: str) -> bool:
    """Sends a member a message and returns whether the mail server took it."""
    try:
        mailer.send(to, subject, body)
    except MailRefused as exc:
        log.warning("mail to %s refused: %s", to, exc)
        return False
    return True
