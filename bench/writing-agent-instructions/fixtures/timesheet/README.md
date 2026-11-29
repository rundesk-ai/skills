# hours

The time tracker I bill clients from. Python 3.10+, standard library only.

```sh
python3 -m hours add "Acme Example" 90 --note "design review"   # logs 90 minutes today
python3 -m hours add "Acme Example" 30 --day 2026-03-02
python3 -m hours report                                         # time per client
python3 -m unittest discover -s tests -t .
```

I run it from this checkout, so the log is `data/hours.log` unless `HOURS_LOG` names another file.
The invoicing app syncs that file every night and bills from it; `docs/log-format.md` says what it
expects.
