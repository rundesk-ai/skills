# AGENTS

`clinicpay` keeps the accounts of one veterinary clinic: invoices, insurance claims, payments,
reminders and monthly statements. The clinic writes about 60 invoices a day, one in four of them for
an insured pet. Python 3.9+, standard library only, one SQLite file.

One desk program calls the package all day, shows each `AccountError` to the receptionist, and
passes ids it has looked up and amounts above zero. `evening.run` is a separate process, at 18:00
when the desk is shut. The practice program, outside this package, adds owners, pets and policies,
records a pet's death, and prints invoices from their stored lines.

## Rules

- **Money is integer cents.** VAT is 20% of an invoice's net sum, rounded half up once. An issued
  invoice never changes.
- **An owner is asked for their share:** the invoice's total, less what has been received for it,
  less what the insurer may still pay. The desk screen, payments and reminders go by this share.
- **Statements show the whole account,** the insurer's part included, so they go by totals and not
  by shares.
- **Claims:** a policy pays a percentage of the invoice after its excess, which comes off the first
  claim of the calendar year; a rejected claim uses none of it. The amount we claim is our estimate:
  the insurer may pay less, never more, and the owner then owes the rest.
- **A check that bounces counts as never received,** on invoices and on statements. The day book
  keeps it, because it lists what came over the desk that day.
- **Nothing we send names a pet that has died.**
- **Reminders** go out 14 days after an invoice's date and every 14 days until the owner's share is
  paid. Sending one twice is better than not sending it.

## Services

- The insurers' portal opens a new claim for every submission, even one it has seen before, and is
  down for some minutes on most days. It pays about a third of claims in two or more remittances,
  weeks apart, and marks the last one final; a final one of 0 cents with nothing before it is a
  rejection. It posts remittances day and night, each dated the day it is posted. Some are for
  claims the clinic sent on paper, which the bookkeeper handles.
- The mail service takes any address and raises `MailError` only while it is down.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
