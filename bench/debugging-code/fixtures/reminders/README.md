# reminders

Schedules a payment reminder for every unpaid invoice and sends the reminders that are due.

## The reminder rule

Our payment terms promise the customer three full business days before the first reminder: the
reminder goes out on the third business day after the invoice date. Business days are Monday to
Friday; there are no holidays in this version.

## Layout

- `reminders/schedule.py` decides the reminder date.
- `reminders/sender.py` sends the reminders that are due, several at a time.
- `reminders/clock.py` is where the code asks for today's date.
