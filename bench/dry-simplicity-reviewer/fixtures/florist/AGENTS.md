# AGENTS

`florist` runs the order book of a flower shop in Bristol: the basket and checkout, the delivery
slots, the workshop's daily papers and the yearly reminders. Customers reach it through the shop's
order screen, about 60 orders a day and 400 in the week before Mother's Day. Python 3.12, standard
library only.

## Rules

- **Money is integer pence**, and every percentage of it goes through `florist.money.percent_of`.
- **Delivery is free when the goods, after any discount, come to £50 or more.** Below that the fee
  depends on the area.
- **Same-day orders close at 14:00, and at 11:00 on Saturdays**, because the van loads early then.
  This holds however a delivery day is chosen. There are no deliveries on Sundays.
- **A customer who cancels at least 24 hours before the slot starts gets everything back**; later than
  that, half. An order can be moved up to the start of its slot, and the refund terms then follow the
  new slot.
- **Damage claims are open for 24 hours after delivery.** The growers set that limit, not the shop.
- Times are the shop's local time, without a zone.

## Layout

- `florist/app.py`: the commands the order screen and the workshop run. The order screen mails
  the texts they print.
- `florist/templates/`: the texts that are printed or emailed, filled with `str.format`.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
python3 -m florist.app shop.json papers
```
