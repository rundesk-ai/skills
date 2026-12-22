# AGENTS

`tickets` sells and checks the tickets of one 180-seat theater: seat holds, orders, refunds and door
scanning, for about 200 shows a year. Node 24+, no dependencies, one SQLite file.

One server process with one connection serves the website, the box office and the two door scanners.
Before it calls the package, the server checks who sends a request, its shape, and that the show,
seats, order and tickets it names exist. It passes the time in as `now`, shows each `Refused` to the
person, lets a cart pay once at a time, and calls `runJobs` again a minute after the last run ends.
When an order is still `paying`, it tells the customer that the tickets come by email if the payment
went through. The box office's planning program adds each show in one go, with its seats and prices,
and never changes one.

## Rules

- **Money is integer cents. Times are milliseconds since 1970.**
- **Holds:** a cart holds up to 8 seats of a show, for ten minutes from its last choice of seats.
  Each choice replaces the one before, and the customer pays the prices in force at that choice.
  Sales end when the show starts.
- **Fee:** 150 cents an order, however many seats.
- **Refunds:** a customer may give tickets back until 24 hours before the show and gets their price,
  not the fee. When the theater cancels a show, each order that still has tickets gets the price of
  those tickets and the fee. Refunds go out with the next `runJobs`.
- **Door:** doors open an hour before the show. A ticket lets one person in once. On slow Wi-Fi a
  scanner sends one scan twice, so a repeat from the same scanner within 20 seconds gets the first
  answer; no usher scans two people that share a ticket that fast.
- **Emails:** sending twice is better than not sending.

## Services

- The payment gateway times out now and then, after 20 seconds, and what it was asked may have been
  done. It acts on one `reference` once: a repeat gets the first answer. `wasCharged` is final five
  minutes after the charge. It accepts every refund up to what was charged, and emails the customer
  about each refund.
- The mail service takes any address and throws `MailDown` only while it is down.

## Build, test & run

```sh
npm test
```
