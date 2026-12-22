# AGENTS

`dispatch` runs the day at a city courier company: jobs, drivers, status changes and the texts
customers get. Node 24+, ES modules, no dependencies. One process serves the office, the booking
site and the drivers' app, and keeps everything in one SQLite file. A normal day is 700 jobs and 25
drivers.

The company's gateway signs people in, checks what they may call, and passes the driver's id. Every
van holds at least 40 parcels.

## Rules

- **Money is integer cents, and times are epoch milliseconds.** The price agreed at booking stands,
  whatever happens to the job or the tariff later.
- **Drivers' phones lose signal, so their taps arrive late, twice or not at all.** A repeated tap
  succeeds and does nothing; a tap that does not fit the job is refused, and the driver sees why.
- **A customer is never told something that is not so.** A text sent twice is better than one lost.
- **A due job goes to any driver on shift with room for it.** A job nobody has room for waits, and
  the next pass tries it again.
- **Jobs already with a driver are changed by phone**, not on the booking site: the office can cancel
  one until it is collected, and nobody can reschedule it.

## Build, test & run

```sh
npm test
npm start
```
