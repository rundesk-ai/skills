# AGENTS

`gym` runs one gym's memberships, freezes, class bookings and monthly billing. Python 3.9+, standard
library only, one SQLite file. The front desk and the website call it all day, and a job runs
`nightly.run` at 02:00. There are about 1,400 members and 60 classes a week.

Membership is paid monthly, in advance, and covers the gym floor. A class costs one credit, and
credits come in packs.

The card gateway gives no answer to about one charge in two hundred. The mail server refuses about
one address in a hundred, mostly mistyped ones.

## Rules

- **Money is integer cents.**
- **A refused email never stops the work it tells about.** It is logged, and the work goes on.
- **A member pays for every day except frozen ones**, until they leave. Suspended members are still
  members: they are billed, and keep the places they already have, but cannot enter, book or freeze
  until they have paid.
- **A member who owes nothing is not suspended.**
- **A place given up less than 12 hours before the class costs its credit.** When the gym cancels the
  class, everyone gets the credit back.
- **What a member owes when they leave stays owed**, and a started month is not paid back.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
