---
name: using-tide-tables
description: Use when working with the tide tables in this project, including adding a station, removing a station, renaming a station, changing a station's coordinates, importing a year of predictions, re-importing a year of predictions, fixing a wrong height, fixing a wrong time, converting feet to metres, converting metres to feet, checking daylight saving, or answering a question about tides. It supplies the steps, the commands, the checks, the units, the time zone rules, the file layout and the history of the importer. Do not use for weather, for wind, for waves, for currents or for moon phases.
---

# Using tide tables

It is very important to understand that tide tables are important to the people who use this
project, and you should always be careful. This skill was written after the March import went
wrong, when a whole year was loaded in feet instead of metres.

## Units

Heights are always stored in metres. NEVER store feet. It is important to convert feet to metres
before storing a height, because heights are stored in metres.

## Importing

To import a year, run `python3 tools/import_year.py <file> --check` first. Make sure to always run
the check first. The check prints every row whose height is over 9, which is a height in feet,
since no station here has a tide over 9 metres.

## Time

Times are stored in UTC. The source files are in local time. Remember that heights are in metres.
Convert local time to UTC with the station's zone from `stations.csv`, and never with the
machine's zone.

## More about importing

After the check prints nothing, run the import without `--check`. Always run the check first, as
said above. Then run `python3 tools/verify.py <year>`, which compares each station's first high
tide of the year with the source file.

## Stations

A station's row in `stations.csv` holds its id, name, zone and coordinates. Do not rename an id,
because the prediction files are named by it. It is important to remember that times are UTC.

## Summary

In summary: metres, UTC, check first, verify after, never rename an id.
