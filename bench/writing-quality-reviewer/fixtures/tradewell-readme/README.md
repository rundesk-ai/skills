# Tradewell exchange

Sellers sell to Tradewell. Buyers buy from Tradewell. Neither side knows who is on the other end; each holds an agreement with Tradewell alone. Tradewell runs the auction, picks the winning bid by the rules the buyer set, delivers the lead, and settles the money.

## Routing rules

Each lead uses the first active rule, in order, whose conditions all match, and is split across its destinations by weight. A lead that matches no rule goes to the seller's fallback buyer.

## Running it

```sh
make dev      # starts the API and the auction worker
make test     # runs the test suite
```
