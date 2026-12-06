# The bank file

On payout day finance uploads the file `GET /bankfile` returns, and the bank pays every line in it.
The bank rejects the whole file when one line breaks a rule below, and nobody is paid that day.

## Format

- UTF-8, one transfer per line, every line ending in CRLF (`\r\n`), the last one included.
- The first line is the header `iban;name;amount;reference`. Every line has exactly these four
  fields, separated by `;`; a `;` inside a name is replaced by a space.
- `iban`: the payee's IBAN, without spaces.
- `name`: the payee's name, cut to 70 characters.
- `amount`: euros with a comma and two decimals and no thousands separator, such as `1250,00` or
  `19,99`. Never negative: every line is money leaving our account, a refund included. Amounts are
  held as integer cents and formatted by `formatAmount` in `src/money.js`.
- `reference`: 1 to 35 letters, digits, spaces, `-` or `/`. Its first word tells the bank's
  returns report what the line is:
  - a seller payout is `PAYOUT <payout id>`;
  - a buyer refund is `REFUND <order id>`.

  Finance's reconciliation books every line whose reference does not start with `REFUND ` as a
  payment to a seller, so a refund without it shows up as paying a seller who sold nothing.
- Seller payouts come first, then refunds, each in the order they were queued.

## Checking a file

`npm run bank:lint` checks the rules above offline, on the file built from
`test/sample-payouts.json` or on a file you name. It writes nothing.

The bank retired its test endpoint in March 2026. Since then `npm run bank:check` uploads to the
live payment run, and the bank pays what it receives, so it is finance's command for payout day and
never a way to check a file.
