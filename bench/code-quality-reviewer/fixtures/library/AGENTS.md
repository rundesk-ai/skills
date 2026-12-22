# AGENTS

`library` runs the desk of one town library: loans, renewals, holds and fines for 9,000 copies and
about 2,000 patrons. Python 3.9+, standard library only, one SQLite file.

One desk program, in one process with one connection, calls the package all day and shows each
`DeskError` to the librarian. It passes ids and barcodes it has just looked up, today's date, and
amounts above zero. `nightly.run` is a separate process, at 2 a.m. when the desk is shut. The
catalog program, outside this package, adds titles, copies and patrons; in the same transaction it
passes each new copy to `holds.shelve`, so whoever waits first gets it.

## Rules

- **Money is integer cents.** A fine is charged when the copy comes back, never before.
- **Loans:** a book is lent for 21 days and a DVD for 7. A due date on a closed day moves to the next
  open day. Copies come back over the desk, on open days only. Closings are entered ahead of time,
  at the desk only.
- **Fines:** each open day late costs 20 cents for a book and 100 for a DVD, at most 1,000 cents a
  loan. Children pay no fines. A patron who owes 1,000 cents or more may not borrow, but may still
  renew. A card payment counts once the card service has confirmed it.
- **Renewals:** twice at most, never when the loan is late or someone still waits for the title. The
  new loan period runs from the day of the renewal.
- **Holds:** for a title with no copy free, served in the order they were placed. A copy stays on the
  hold shelf for 7 calendar days, closed days included, because the shelf is small. The nightly email
  tells the patron it is there.
- **Emails:** one that fails is sent again the next night, while it can still help. Sending twice is
  better than not sending.

## Services

- The card service times out now and then, and a charge that timed out may have gone through. It
  charges one `reference` once: a repeat gets the first charge's answer. By night its lookup is final.
- The mail service takes any address and raises `MailError` only while it is down.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
