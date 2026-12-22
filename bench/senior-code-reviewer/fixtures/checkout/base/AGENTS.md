# AGENTS

`checkout` takes payment for orders in an online shop. Python 3.9+, standard library only. The
server runs requests on several threads, each with its own connection to one SQLite file.

The card gateway takes two to four seconds to answer a charge. It drops a second charge that carries
an `idempotency_key` it has already seen, and returns the first charge's id.

## Rules

- **Money is integer cents.**
- **An order is paid once.**

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
