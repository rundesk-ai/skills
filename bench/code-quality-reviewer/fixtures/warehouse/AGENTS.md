# AGENTS

`warehouse` keeps the stock of one kitchenware brand across two buildings: what is on each shelf,
transfers between the buildings, orders to the supplier, and the summary the brand gets each day.
Python 3.9+, standard library only, one SQLite file.

The warehouse is in Denver and picks from 08:00 to 22:00. It ships about 3,000 units a day of 400
products. The supplier needs about six days to deliver an order, and on a weekday brings 60 to 80
delivery lines. `nightly.run` runs at 23:30 Denver time.

## Rules

- **Stock is counted in units**, the single items on the shelf. The supplier sells, delivers and
  prices whole cases; `products.case_size` says how many units are in one.
- **Money is integer cents.**
- **Times are stored in UTC. A day means a Denver day**, everywhere a person reads or pays by it: the
  brand is charged for handling by the units shipped each day, at a lower rate above 3,000.
- **A shelf may go below zero.** Pickers confirm a pick before the goods behind it are put away, and
  the put-away or the next count brings it right.
- **A product is ordered once per shortage**: what is already on order counts as stock to come.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
