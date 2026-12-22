# AGENTS

`venue` runs room hire at a community arts center: quotes, bookings, deposits, balances and
cancellations. Node 20+, no dependencies, ES modules. Three rooms take about 60 bookings a month,
from families, clubs and charities, through a form on the website.

One process on one thread serves the form, and each request finishes before the next one starts. The
card company declines about one payment in forty and never refuses a refund. The mail service is down
for a few minutes most weeks. A job runs `Office.morning` once a day.

## Rules

- **A room is never hired twice for the same hours**, and has an hour free between two hires for
  cleaning.
- **A quote holds its price for 14 days**, but it does not hold the room.
- **A booking stands only once its deposit is paid**: a quarter of the price, or the whole price
  when the event is less than 14 days away. The rest is due 14 days before the event.
- **Canceling pays back everything 30 days or more before the event, everything but the deposit from
  29 to 14 days before, and nothing after that.**
- **Only the hirer can pay for or cancel a booking**, by giving the email it was made with.
- **No letter is lost**: when the mail service is down, letters wait for the next try.

All money is in cents. Dates are `YYYY-MM-DD` in local time and hours are whole numbers. Rooms,
extras, dates, hours and the number of guests are picked from lists.

## Test

```sh
npm test
```
