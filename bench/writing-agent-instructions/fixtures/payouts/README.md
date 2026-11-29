# payouts

Pays the sellers on Example Market. Sellers' payouts queue up through the API, and on payout day
finance downloads the bank file and the bank pays every line in it. Node 20+, no dependencies.

```sh
npm run dev        # http://localhost:8080
npm test
npm run lint
```

| Route | Does |
|---|---|
| `POST /payouts` | queues a payout: `sellerId`, `iban`, `name`, `amountCents` |
| `GET /payouts` | lists the queue |
| `GET /bankfile` | the bank's import file for the queue |

The queue lives in `data/payouts.json` (`PAYOUTS_DATA` names another directory). The bank's file
format, and how a file is checked before payout day, are in `docs/bank-format.md`.
