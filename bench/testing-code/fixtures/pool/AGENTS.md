# pool

Prices a visit to the town swimming pool. Python 3.9+, standard library only. The till asks for a birthday and prices
the visit on the day the person comes in. It only accepts a real date in the past.

## Rules

- **Under 5 swims free**, 5 to 15 pays 600 cents, 16 and over pays 1200 cents.
- **Someone's age goes up on their birthday.** Born on 29 February, it goes up on 1 March in other years.
- **A resident's card takes 200 cents off** any price that is not free.
- **The pool is closed on Mondays.** The till says so and sells nothing.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
