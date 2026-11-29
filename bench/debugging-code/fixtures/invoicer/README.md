# invoicer

Prints the subtotal, tax and total for an invoice file.

```sh
python3 -m invoicer samples/inv-1042.json
```

## How totals are computed

- Every amount is an integer number of cents.
- Tax is charged per line: unit price times quantity times the line's tax rate, rounded to the
  nearest cent, with a half cent rounded up. This is the rule our tax filings follow.
- The invoice tax is the sum of the line taxes; the total is the subtotal plus the tax.

The tax rate is written in the invoice file as a decimal string, such as `"0.0825"`.
