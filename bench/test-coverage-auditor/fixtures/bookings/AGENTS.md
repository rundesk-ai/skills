# AGENTS

`bookings` takes table reservations for one restaurant. Python 3.9+, standard library only. One
process on one thread serves the booking form, which sends the name and email as the guest typed them
and the party as a whole number picked from a list.

The mail service is down for a few minutes most weeks.

## Rules

- **A booking is for one to twelve guests.** The restaurant takes larger groups by phone.
- **A booking needs a name and an email with an @.** The form shows the guest what is missing.
- **Parties of six or more pay a deposit** of 1000 cents a guest.
- **Only the guest who booked can cancel**, by giving the email the booking was made with.
- **A confirmation is never lost**: when the mail service is down, it waits for the next send.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
