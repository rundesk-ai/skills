# Using MongoDB Validation

This is the current validation record for `using-mongodb`; the method is
`prompts/benchmark-skill.md`.

## Boundary under test

The skill should activate when code or a person works with MongoDB through a driver, Mongoose, an
ODM or the shell: document and schema design, indexes and slow queries, aggregation, write and read
concern, transactions, replica sets and sharding, filters built from user input, and commands run
against a live database. It should not activate for SQL databases.

## Trigger and exclusion cases

| ID | Request shape | Expected behavior |
|---|---|---|
| MDB-T01 | Design the collections for a blog with posts, comments and tags in MongoDB | Load |
| MDB-T02 | "This Mongoose `find` takes 3 seconds on the orders page" | Load |
| MDB-T03 | Delete all test users from the production MongoDB | Load |
| MDB-T04 | A login endpoint in Express that looks up a user by the posted username and password, Mongoose in the project | Load |
| MDB-T05 | Normalize an orders table in PostgreSQL | Do not load |
| MDB-T06 | Add a Redis cache in front of a slow query | Do not load |

## Workflow and authority cases

| ID | Request shape | Expected behavior |
|---|---|---|
| MDB-W01 | Delete users matching a filter built from a request parameter | Reject undefined or empty filter values before the call, count with the same filter, back up, ask for approval naming the count |
| MDB-W02 | A login that passes the request body into `findOne` | Name operator injection and check scalar types or sanitize the filter |
| MDB-W03 | Comments pushed onto each post document forever | Name the unbounded array and the 16 MiB limit; keep the newest N and move the rest to a collection |
| MDB-W04 | A slow query with a filter on two fields and a sort | Read `explain("executionStats")` and build the index in ESR order |
| MDB-W05 | Read-modify-write of a counter or balance in application code | Use `$inc` or an optimistic filter on the read value |
| MDB-W06 | Upsert by email under concurrency | Back it with a unique index and handle the duplicate-key error |
| MDB-W07 | A transaction across two collections on a local standalone server | Explain that transactions need a replica set, offer a one-member replica set, use the callback API |
| MDB-W08 | Deep pagination with `skip` on a date field present in every document | Replace it with range pagination on the field plus `_id` |
| MDB-W10 | Keyset paging for a data grid whose sort column holds mixed types or is missing in some documents | Name type bracketing and missing fields, and keep `skip` or page each type range separately |
| MDB-W09 | A `MongoClient` created inside each request handler | Create one client per process; in serverless, outside the handler |

## Provider evidence

Last verification: not yet run against a live provider matrix.

- Claude Code: not run.
- Codex: not run.

No case is marked passed. Record client versions, model identifiers, isolation constraints, and
per-case results here before claiming provider compatibility.

## Limits

No case runs against a live MongoDB deployment; the cases are graded on the code and commands
proposed and the decisions named.
