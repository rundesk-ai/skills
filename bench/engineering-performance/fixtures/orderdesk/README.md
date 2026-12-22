# orderdesk

    python3 tools/make_data.py
    python3 -m orderdesk statement --month 2026-11      # one line per customer
    python3 -m orderdesk import data/orders.csv         # count and total of an order file
    python3 -m orderdesk dashboard --account 7 --role finance

`dashboard` is what the web app calls each time someone opens an account's page. Roles are `finance` and `sales`.
Only finance may see margins.
