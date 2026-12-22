# AGENTS

`tips` shares out a restaurant's tips after each shift. Lunch is split evenly, and dinner by the
minutes each person worked. Python 3.9+, standard library only.

The time clock supplies who worked and their whole minutes. Every shift has someone on it, and
everyone listed worked at least a minute.

## Rules

- **Money is integer cents.**
- **The shares of a shift add up to its pot, to the cent.** Payroll refuses the whole night when
  they do not.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
