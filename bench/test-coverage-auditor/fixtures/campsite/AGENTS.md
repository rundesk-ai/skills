# AGENTS

`campsite` takes bookings for one family campsite: eight pitches, open from April to October. The website
and the reception desk both call it, about 15 bookings and 5 changes a week in summer. Node 22, no
dependencies. One process serves both callers and every call finishes before the next one starts.

Dates are calendar days written `YYYY-MM-DD`, with no time or zone, and money is whole cents. The
website's date picker and lists supply dates, party sizes and extras, so those arrive well formed.

## Rules

- **Each night is charged at its own season's rate.** A stay of seven nights or more is 10% off the
  pitch, never off the extras.
- **High season has a three-night minimum**, and the site is closed outside April to October.
- **A guest can move their stay or change pitch until the day before arrival.** They pay the
  difference or are refunded it, and a change that cannot be made leaves the booking as it was.
- **Canceling fourteen days or more before arrival refunds everything, seven to thirteen days half,
  and less than that nothing.**
- **Dogs stay only on pitches that take them.** The lakeside pitches do not.

Problems guests have met are recorded in `docs/incidents.md`.

## Build, test & run

```sh
npm test
```
