# ledger

Every night `ledger.export` totals each customer's invoices and adjustments for the billing period
so far, converts them to US dollars, and posts one line per customer to the finance system.

- An invoice is converted at the exchange rate in effect on the invoice date (`data/rates.csv`).
- Adjustments (credits and fees) are always in US dollars.
- A customer's line is the sum of its converted invoices and its adjustments, in cents.

`data/` holds a snapshot of the production tables for local runs; see `data/README.md`.
