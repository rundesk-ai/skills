# AGENTS

`payslips` works out the pay of 240 people at a chain of bakeries: hours, overtime, deductions,
payslips and the payments sent to the bank. Python 3.9+, standard library only. Everyone is paid by
the hour, once every four weeks, and most people work one Sunday a month. Two payroll clerks use it
from one computer, one at a time.

The clerks press Pay again whenever they want to see the list of payments. The bank's service is
down for an hour a few times a year.

## Rules

- **Hours over 40 in a week are overtime at time and a half. Sunday hours are paid double and do not
  count toward the 40.** A shift belongs to the day it starts on.
- **A payslip never changes once its period is run.** A mistake is put right on the next one.
- **Money paid by mistake comes back slowly:** at most a tenth of gross pay each period, until it is
  all repaid.
- **A court order never leaves someone with less than 800.00 for the period.** What cannot be taken
  is not carried over; the court collects it.
- **Each period is paid once.**
- **Totals for the year start again with each tax year.** They are printed on the payslip for the
  employee's records, and nothing is worked out from them.

All money is in cents. The clerks pick employees and periods from lists.

## Test

```sh
python3 -m unittest discover -s tests -t .
```
