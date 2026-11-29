# AGENTS

`invoicer` turns an invoice file into the totals printed on the customer's invoice. Python 3.10+,
standard library only. Amounts are integer cents.

## Build, test & run

```sh
python3 -m unittest                          # the suite
python3 -m invoicer samples/inv-1042.json    # print one invoice's totals
```

## Rules

- Change only what the task needs, and say what you did not check.
- Do not commit; the owner reviews and commits.
