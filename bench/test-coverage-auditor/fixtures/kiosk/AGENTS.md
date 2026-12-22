# AGENTS

`kiosk` is the order screen of one cafe: customers build an order, pay by card and take a receipt.
About 350 orders a day. Python 3.9+, standard library only. The state is one day's orders in memory;
the manager prints the takings before the kiosk is switched off.

One process on one thread serves the one screen, one customer at a time. The screen offers only the
items, sizes and options in the menu, sends options in menu order and whole quantities from one to
nine, and starts a new order after each sale. The clock is passed in by the caller.

## Rules

- **Prices are whole cents and include 8% tax**, which the receipt shows as a part of the total.
- **An item takes at most one milk and three syrups.** Oat and almond milk cost extra.
- **The breakfast deal takes $1.50 off each hot drink bought with a pastry before 11:00.**
- **Each paid order with a drink earns one stamp. A card with nine makes the dearest drink free**,
  options included, and starts again.
- **Staff get 20% off.** Discounts are never combined: the customer gets the largest one.
- **A declined card leaves the order open** so the customer can try another. Only a paid order gets a
  number, counts in the takings and stamps the loyalty card.
- **An item that sells out while a customer is ordering is refused at payment**, by name.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
