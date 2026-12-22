# AGENTS

`choir` keeps the books of an amateur choir: 70 singers, a rehearsal every week, five concerts a
season and the dues. The secretary and the treasurer run it on a shared computer. Node 24, no
dependencies. Every season starts with a new data file.

## Rules

- **Money is integer cents**, and every percentage of it goes through `percentOf` in `src/numbers.js`.
- **Dues are €12 for each month of membership in the season**, the first and the last month
  included. Students pay half; our members' meeting decided that.
- **Concession tickets are half price because the concert hall's contract says so.** The hall can
  change that without us.
- **A singer may sing in a concert after attending 75% of the rehearsals since joining**, which is
  the conductor's rule. **A voice is short when fewer than 75% of its singers are in the lineup**,
  which is the committee's. They are discussed and changed separately.
- **`data/reminders.json` says which reminders go out and with what text.** The treasurer edits it.
- **`federation` writes the file the national choir federation imports** for its insurance. The
  columns are the federation's.
- **Calendar times carry no zone.** Phones then show them in the choir's own time.
- Days are ISO dates, and functions take `today` instead of reading the clock.

## Layout

- `src/cli.js`: every command, and the only place that loads and saves the data file.
- `templates/`: what the label printer gets.

## Build, test & run

```sh
npm test
node src/cli.js season.json lineup 1
```
