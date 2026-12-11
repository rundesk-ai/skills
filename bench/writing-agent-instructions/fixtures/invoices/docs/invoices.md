# Invoices

Money is integer cents everywhere. `src/money.js` is the only place cents become text.

## Totals

- A line's amount is its quantity times its unit price in cents.
- The subtotal is the sum of the line amounts.
- A discount is a whole percentage from 0 to 100. It applies to the subtotal and is rounded once,
  half up, to whole cents. The total is the subtotal minus the discount.
- A quantity is a positive whole number. An invoice with any other quantity, or a discount outside
  0 to 100, is refused: the mailer would send it otherwise.

## Text

An invoice opens with the studio's name, then the customer's name and address, then one row per
line, then the subtotal, the discount when there is one, and the total. A credit note has the same
shape, headed CREDIT NOTE.
