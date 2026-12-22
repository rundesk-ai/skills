# AGENTS

`parking` runs street parking for one town: resident permits, paid tickets, fines and appeals.
Python 3.9+, standard library only. About 4,000 cars a day buy a ticket, wardens issue 60 fines a
day, and one appeal in three is accepted. The town hall runs one process on one thread, and each
request finishes before the next one starts.

The card company declines about one payment in thirty, mostly for lack of funds.

## Rules

- **A day's parking never costs more than the zone's daily cap**, however long the car stays.
- **A permit runs for one year.** Renewed before it ends, it runs one year on from its old end, so
  residents lose nothing by renewing early.
- **A fine is halved for 14 days, whole for the next 14, and then rises by half.**
- **An appeal stops the clock.** Rejected, it gives the driver 14 days from the decision to pay half.
  Accepted, it cancels the fine and pays back whatever the driver has paid.
- **Only the driver of the fined car can appeal**, by giving its plate.
- **Nothing counts as paid until the card payment goes through.**

Dates and times are the town's local time. Plates arrive as people type them; zones and offenses are
picked from a list.

## Test

```sh
python3 -m unittest discover -s tests -t .
```
