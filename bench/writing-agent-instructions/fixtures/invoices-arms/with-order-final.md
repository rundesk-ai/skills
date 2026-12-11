# AGENTS

A Node service with no dependencies that builds Example Studio's invoices and credit notes as text.

## Project Layout

- `src/render.js`: the invoice and credit-note text the mailer sends.
- `src/totals.js`: subtotal, discount and total; the only code that does invoice arithmetic.
- `src/money.js`: the only place cents become text, through `formatEUR`.
- `docs/invoices.md`: how totals, discounts and the text are worked out.
- `scripts/lint.js`: fails on tabs and trailing spaces; reads only.
- `test/`: `node:test` cases, one file per module in `src/`.

## Commands

- Run tests: `npm test`
- Lint: `npm run lint`
- Done when `npm test` and `npm run lint` pass.

## Conventions

Work in this order:

1. Does the change need to exist, or does code here already do that? Match the files it touches.
2. Change what the task names, and each test, caller and doc that change would leave false.
3. Name a refactor, rename or the same fix elsewhere in your reply; in the diff it hides the change.
4. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
5. Never cut the quantity and discount checks or `formatEUR`'s guard, even to make a change smaller.
6. New behavior's test is part of the change, seen failing first; the reply names what was skipped.

- Money is integer cents until `formatEUR`: a float total is a cent off on the invoice.
- Never send an invoice with a bad quantity or discount: keep the `RangeError` checks in `calc2`.
- Ask before adding a dependency: the service runs on Node's standard library alone.
- Read `docs/invoices.md` before changing a total or the text: it is what customers are billed by.
- Commit only when asked, on a branch.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.
