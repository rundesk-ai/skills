# AGENTS

`chargepoints` bills drivers at a chain of electric car charging stations, about 900 sessions a day.
Python 3.9+, standard library only. When a driver unplugs, the station queues a job; one worker takes
the jobs in turn. The payment provider answers slowly at busy hours, and a few requests a day time
out.

## Rules

- **A session is paid once.**
- **Money is integer cents, energy is integer watt-hours.**

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
