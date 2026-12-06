# Examples

Read this before writing or reviewing an `AGENTS.md`. Copy the shape and the length, not the text:
every line must be true of the project it lands in.

## A whole file

A tide-alert service, in the five sections. 37 lines.

```markdown
# AGENTS

A Go service that polls harbour tide gauges and texts boat owners before low water. It is built for
owners who keep boats in tidal harbours and can't watch the tide themselves. Owners pay per alert,
so a missed alert can strand a boat and a duplicate one costs the owner money.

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

## Conventions

- Never send a real SMS from a test or `make dev`: owners are billed. Use `sms.Fake`.
- Times are UTC in storage, local only in `alert.Render`: a local time stored once shifts alerts.
- Every alert carries an idempotency key from `alert.Key`: a retry must not text twice.
- Never edit a migration that has run; add the next numbered file.
- Ask before adding a dependency: the service builds from the standard library and two modules.
- Read `docs/gauges.md` before adding a harbour: each feed has its own quirks.
- Match the files beside the one you change before adding anything new.
- Make the smallest complete change: finish every place it reaches; never cut `alert.Key`.
- New behavior gets a test seen failing first; the reply names what was skipped.
- Commit only when asked, with no agent name. `CLAUDE.md` is an identical copy; change both.

## Skills

Check every skill you have and load each one that relates, before editing.

- `go-house-style`: any Go code.
- `test-practice`: adding or changing a test.
- `owner-notes`: messages or notes for boat owners.
```

## Lines that work

- **A brief with its stakes:** "It is installed on other people's machines, stores API credentials,
  and is called by scripts that parse its output."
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
