# Examples

Read this before writing or reviewing an `AGENTS.md`. Copy the shape and the length, not the text:
every line must be true of the project it lands in.

## A whole file

A tide-alert service, in the six sections.

```markdown
# AGENTS

A Go service with Postgres that polls harbour tide gauges and texts boat owners before low water.

## Project Layout

- `cmd/tidewatch/main.go`: the entry point; wires the poller, the scheduler and the SMS client.
- `internal/gauge/`: reads gauge feeds; the only code that talks to the harbour API.
- `internal/alert/`: decides who gets an alert and when; the only code that sends one.
- `internal/sms/`: the SMS provider client; called only from `internal/alert/`.
- `internal/store/`: Postgres queries; nothing else imports `database/sql`.
- `migrations/`: numbered SQL files, applied in order at start-up.
- `testdata/`: recorded gauge feeds the tests replay.

## Commands

- Fast check for one package: `go test ./internal/<package>/`, seconds.
- Full gate: `go test ./... && golangci-lint run`, about two minutes; run it in the background.
- Run locally against recorded feeds: `make dev`

## Workflow

1. Does the change need to exist, or does code here already do that? Match the files beside it.
2. Load every skill that fits the work before editing: the skills below, then check every other
   skill you have and load each one that relates.
   - `go-house-style`: any Go code.
   - `postgres-practice`: any query, migration or schema in `internal/store/` or `migrations/`.
   - `test-practice`: adding or changing a test.
   - `owner-notes`: any message or note a boat owner reads.
3. Change what the task names, and each test, caller and doc that change would leave false.
4. Unasked limits, steps, wider access, refactors and fixes elsewhere go in the reply, not the diff.
5. Build only what is needed, as plainly as it works: no abstraction or option it doesn't need.
6. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
7. Never cut `alert.Key` or `sms.Fake`, even to make a change smaller.
8. Write new behavior's test and see it fail before its code.
9. Use the subagents below where they fit: have the one for the change review the diff once, and
   fix what is in scope; check every other subagent you have and use each one that fits.
   - `code-reviewer`: a code diff, before you commit.
10. Run the fast check while working and the full gate once, at the end.

## Rules

- Never send a real SMS from a test or `make dev`: owners are billed. Use `sms.Fake`.
- Times are UTC in storage, local only in `alert.Render`: a local time stored once shifts alerts.
- Every alert gets an idempotency key from `alert.Key`: owners pay per alert; a retry texts once.
- Never edit a migration that has run; add the next numbered file.
- Ask before adding a dependency: the service builds from the standard library and two modules.
- Read `docs/gauges.md` before adding a harbour: each feed has its own quirks.
- Branch from `main`; CI must pass before merge.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Done when

- The full gate passes on the final tree.
- A new harbour has a recorded feed in `testdata/` that its test replays.
- Each Workflow step was followed, checked once; the reply names any skipped, and why.
```

## Lines that work

- **A one-sentence brief with its stack:** "A full-stack web app: a Rust backend with Postgres,
  serving Inertia pages built in React, TypeScript and Tailwind."
- **A never-rule with its reason and the alternative:** "Never touch `.env`: read config only
  through `config/`."
- **A layout line with its boundary and its exception:** "`internal/store/`: every query; nothing
  else imports `database/sql` except `cmd/backfill`, the known exception."

## What these files get wrong

- **Galleries inlined.** Hundreds of lines of good and bad code samples loaded on every turn. Keep
  the rule in one line; move examples to `CONVENTIONS.md` only if needed.
- **Walls of text.** Bullets of three lines each. One line per rule.
- **A template rule the fork contradicts.** A rule naming a layer the fork never had.
- **Copies that drifted.** `CLAUDE.md` gained rules `AGENTS.md` lacks, because only prose said to
  keep them identical.
- **Stale paths and names.** A retired folder layout, a renamed tool. Agents trust them and fail.
- **Bold everywhere.** When everything is emphasised, nothing is.
