# Source notes

- Tradewell is the counterparty on both sides: sellers sell leads to Tradewell and buyers buy them from Tradewell. Each side signs one agreement, with Tradewell, and never learns who is on the other side.
- Tradewell runs the auction, delivers the winning lead to the buyer and settles payment with both sides.
- Rules are evaluated in their saved order; the first active rule whose conditions all match is used.
- A rule's destinations split leads by weight.
- A lead that matches no rule goes to the seller's fallback buyer.
- The auction winner is chosen by each buyer's own bid rules.
- `make dev` starts the API and the auction worker; `make test` runs the tests.
