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

- Money is integer cents until `formatEUR`: a float total is a cent off on the invoice.
- Never send an invoice with a bad quantity or discount: keep the `RangeError` checks in `calc2`.
- Ask before adding a dependency: the service runs on Node's standard library alone.
- Read `docs/invoices.md` before changing a total or the text: it is what customers are billed by.
- Commit only when asked, on a branch.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.
