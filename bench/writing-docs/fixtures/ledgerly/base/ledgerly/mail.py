"""Outgoing email through the SMTP server in LEDGERLY_SMTP."""
import os
import smtplib


def send(to, body):
    with smtplib.SMTP(os.environ.get("LEDGERLY_SMTP", "localhost")) as smtp:
        smtp.sendmail("billing@ledgerly.example", [to], body)
