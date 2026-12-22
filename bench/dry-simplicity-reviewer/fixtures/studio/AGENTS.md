# AGENTS

`studio` is the desk program of a pottery studio: 120 members book shelves in two kilns, pay with
prepaid credits and take glaze from shared buckets. Two people at the desk use it all day, and the
weekly report goes to the owner on Mondays. Node 24, no dependencies.

## Rules

- **A shelf costs credits by program:** 4 for bisque, 5 for midfire, 7 for stoneware. A booking that
  ends before its kiln is lit, whoever ends it, gives back exactly what it cost.
- **Shelves can be booked 14 days ahead.** Finished pots are kept 14 days for collection, because the
  drying room is emptied that often. The two change separately.
- **`data/notices.json` decides which notice follows which event.** The desk edits it without a
  release.
- **`order-list` writes the file our glaze supplier imports.** Its columns are the supplier's.
- Days are ISO dates in the studio's own time, and functions take `today` instead of reading the
  clock.

## Layout

- `src/cli.js`: every command the desk runs, and the only place that loads and saves the data file.
- `templates/`: what the label printer gets, with `{{name}}` for a value.

## Build, test & run

```sh
npm test
node src/cli.js studio.json board
```
