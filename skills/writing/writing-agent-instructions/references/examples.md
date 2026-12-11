# Examples

Read this before writing or reviewing an `AGENTS.md`. Copy the shape and the length, not the text:
every line must be true of the project it lands in.

## A whole file

A tide-alert service, in the six sections. 55 lines.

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

- Run tests: `go test ./...`
- Lint: `golangci-lint run`
- Run locally against recorded feeds: `make dev`
- Done when `go test ./...` and `golangci-lint run` pass.

## Conventions

Work in this order:

1. Does the change need to exist, or does code here already do that? Match the files it touches.
2. Change what the task names, and each test, caller and doc that change would leave false.
3. Name a refactor, rename or the same fix elsewhere in your reply; in the diff it hides the change.
4. Make the smallest complete change: add nothing unasked; fix what it breaks; drop what it orphans.
5. Never cut `alert.Key` or `sms.Fake`, even to make a change smaller.
6. New behavior's test is part of the change, seen failing first; the reply names what was skipped.

- Never send a real SMS from a test or `make dev`: owners are billed. Use `sms.Fake`.
- Times are UTC in storage, local only in `alert.Render`: a local time stored once shifts alerts.
- Every alert gets an idempotency key from `alert.Key`: owners pay per alert; a retry texts once.
- Never edit a migration that has run; add the next numbered file.
- Ask before adding a dependency: the service builds from the standard library and two modules.
- Read `docs/gauges.md` before adding a harbour: each feed has its own quirks.
- Branch from `main`; CI must pass before merge.
- Fix a wrong path or command here; change the rest only when the owner asks, not for a session.
- `AGENTS.md` and `CLAUDE.md` are identical.

## Skills

Check every skill you have, not only these, and load each one that relates before editing.

- `go-house-style`: any Go code.
- `test-practice`: adding or changing a test.
- `owner-notes`: messages or notes for boat owners.

## Subagents

Check every subagent you have, not only these, and use each at the moment its line names.

- `code-reviewer`: before you commit a change, have it review the diff.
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
