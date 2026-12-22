# AGENTS

`ferries` sells tickets and runs the port desks for a ferry line between Carrick, on the mainland,
and the island of Innis: six sailings a day, up to 900 passengers in summer. The web shop, the two
desks and the ships' crews all use it. Python 3.12, standard library only.

## Rules

- **Money is integer cents**, and every percentage of it goes through `ferries.money.percent_of`.
- **A passenger pays by their age on the day of sailing**, wherever the ticket is sold: under 2 free,
  under 16 half, otherwise the full fare. Vehicles pay for each metre begun.
- **The coastguard sets the life jacket sizes** (infant under 2, child under 12), and our safety
  office decides that nobody under 16 travels without an older passenger. Neither follows the fares.
- **Check-in closes 30 minutes before departure for a booking with a vehicle and 15 minutes before it
  for foot passengers.** Someone who arrives later is not let on.
- **A customer who cancels at least 24 hours before departure gets 90% back**, later nothing. When we
  cancel a sailing, everyone gets everything back.
- **`data/alerts.json` lists what happens for each weather alert.** The harbor office edits it.
- **The coastguard imports `manifest.csv`**, and its columns are theirs.
- Times are local to the ports, without a zone.

## Layout

- `ferries/app.py`: the commands the shop, the desks and the crews run.
- `templates/`: texts for people, filled with `str.format`.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
python3 -m ferries.app line.json board Carrick
```
