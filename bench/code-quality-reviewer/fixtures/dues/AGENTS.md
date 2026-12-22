# AGENTS

`dues` charges a gym's members their monthly dues. One job runs `collect` every night. Python 3.9+,
standard library only.

The card gateway times out on about one charge in two hundred, and a charge that timed out has often
gone through. The gateway drops a second charge that carries a `reference` it has already seen, and
returns the first charge's id.

## Rules

- **Money is integer cents.**
- **A member pays each month's dues once.**
- **Dues fall on the first of the month**, stored as `YYYY-MM-01`.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
