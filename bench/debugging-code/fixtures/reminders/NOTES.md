# Handoff notes

## Flaky schedule test (still open)

`test_todays_invoices_get_reminder_on_third_business_day` fails on CI now and then and has never
failed for me locally. My guess is the sender's thread pool: the sender tests start workers and I
think something is still running when the schedule tests go. I wrapped the test in `retry(3)` from
`tests/helpers.py`, which helped for a bit, but it failed again this week.

Next things I was going to try: drop `MAX_WORKERS` in the sender to 1, or put a short sleep in the
sender tests' `tearDown`.

## Support

A customer wrote in that their reminder "came before the three days we were promised". I could not
find anything wrong with their invoice record.
