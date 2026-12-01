# Reference pages

Read this before writing a page for something a person calls or configures: a command, a setting or a
settings file, an HTTP endpoint, an event, a function a project publishes, or a form. It holds the reader
such a page serves, the sections each kind carries, the contract every input and error meets, how
examples are made, and a command page and an endpoint page written well and written badly.
[Naming and grammar](naming-and-grammar.md) holds the rules for the names these pages are made of.

A reference page is still a page: front matter, a lead that says what the thing is, noun headings,
citations. What changes is the reader and the register.

## Reader

The reader is about to call the thing. They arrive knowing what they want done and look up exactly how.
**The bar: the reader can use the surface correctly from the page alone**, without reading the code or
asking the people who built it, and when a call fails, can tell from the page why and what to do.

- **Dense and factual.** A table for parallel facts; prose for behavior a table cannot hold.
- **The names the software owns are the content.** Write them exactly, as code, starting with the
  subject: the lead names it as a caller types it (`` `POST /invoices/{id}/archive` ``, `` `export` ``),
  and the title gives the same name.
- **Only the published surface.** The function that implements it belongs in the footnotes, never in
  the prose.
- **One page per command or endpoint**, or per small group, in a folder whose `README.md` lists every one
  on a row. Completeness is then checkable by counting rows against the code.
- **Explanation lives on its topic page.** The lead links there, saying what that page covers; the topic
  page links back to the reference.
- **Every row cites, and every sentence.** Each type, default, limit, status and message is a figure a
  caller relies on, so each table row carries a footnote in one of its cells, reused across rows that rest
  on the same code.

## Sections

Sections in this order. Leave out a section that does not apply; never write an empty one.

### Command

| Section | Holds |
|---|---|
| Usage | the command line exactly as its help prints it, then one real call |
| Options | Option · Meaning · Default |
| Arguments | Argument · Meaning, with whether each is required |
| Output | what it prints, on standard output or standard error, and what it changes on disk |
| Exit codes | every code, the condition that produces it, and its message where it has one |

### Setting

A setting is a sentence or a table row on the page whose behavior it changes, not a page of its own: its
name as typed, its type, its default, its range, and what it changes. A page of settings is right only
for a screen or file of them a person edits, and it then links the page each setting changes.

### Settings file

Only for a file the project defines and a person edits.

| Section | Holds |
|---|---|
| Location | where the file lives, its name, and its format |
| Keys | Key · Type · Default · Meaning, in the order the file lists them |
| Validation | each value that is refused, and the exact message |
| Example | a short real file, fenced with its language |

### HTTP endpoint

| Section | Holds |
|---|---|
| Request | the method and path exactly, then one real request |
| Authentication | what the request must carry, and what a missing or wrong credential returns |
| Parameters | Name · In (path, query or header) · Type · Required · Meaning |
| Body | Field · Type · Required · Meaning, with units, limits, and what absent and null each mean |
| Responses | Status · When · Body |
| Errors | Status · Code · Condition · Message |
| Limits | rate, size, timeout, pagination, and whether a repeated call is safe |
| Example | one real response, and one real failure |

### Event

| Section | Holds |
|---|---|
| Name | exactly as a consumer subscribes to it |
| Trigger | what has happened when it is sent |
| Payload | Field · Type · Meaning |
| Delivery | ordering, repeats and retention, only as far as the code establishes them |

### Published function

| Section | Holds |
|---|---|
| Signature | exactly as a caller imports and calls it |
| Parameters | Parameter · Type · Required · Default · Meaning |
| Returns | what comes back, and in which cases |
| Errors | what it raises, the condition, and the message |
| Example | one real call and its result |

### Form

A form, or a flow of questions. Every question, answer and message is copied from the interface, word for
word, as code.

| Section | Holds |
|---|---|
| Flow | one diagram of the question groups in order, then one per group for its branches, each within about ten steps |
| Groups | a table per question group: # · Question · Answers · Required · Shown when · Field |

## Contract

- **Every input answers four questions**: its type, whether it is required, its default, and what it
  does. A blank cell is a gap; find the answer in the code, or leave the row out and ask.
- **Conditions are stated as conditions.** "Required when `mode` is `replace`", never "sometimes
  required".
- **Units and limits are figures**: "1 to 8", "in seconds", "at most 60 a minute".
- **Absent, null, zero and empty are four different facts.** Say which a field accepts and what each
  means.
- **Every error is quoted exactly**: its status or exit code, its error code if it has one, the condition
  that causes it, and the message word for word. Errors are the half of a contract an integrator needs
  most and the half most pages leave out: a caller can guess the success from one call, and cannot guess
  the failures without meeting them.
- **What is refused is documented where a reader would try it**: an unknown field, two options that
  cannot be given together.
- **Side effects are stated**: what the call writes, sends or deletes, and whether calling it twice is
  safe, only as far as the code establishes it.
- **Say what a caller cannot guess, and nothing they can.** "`id` — the id" is not a meaning.
- **A deprecated input is marked in its row**, with its replacement. History belongs in the release
  notes.

## Examples

- **One example that works, copied from a real run**, with the output it produced. A template such as
  `[options] <name>` under a heading called Example teaches nothing.
- **Placeholders are capitals** in usage lines (`FOLDER`, `TOKEN`); examples use real values.
- **Show one failure** beside the success: the smallest wrong call and its exact error.
- **Only stable output.** Leave out timestamps, generated ids and machine paths, or say beside the sample
  that they differ on each run.
- **A fragment says it is one**, beside it, not in a note further down.
- **The sentence introducing a sample carries its citation**; the sample itself is code and needs none.

## Accuracy

- **Copy the structure from the source of truth**: the help output, the route definition, the schema,
  the signature. Cite where it is defined. Never retype an option list from memory.
- **Run it before writing it.** Produce every example and every quoted error, then paste what was
  produced. Run only what is safe to run: a read, a dry run, a test account.
- **When the definition changes, the page changes in the same change.** A wrong reference is worse than
  none, because it is followed.
- **The page is written, not generated.** A page produced from the definition agrees with it whatever it
  does, so it never shows the code disagreeing with what was intended.
- **Where the code and an older description disagree**, the page describes the code, and the
  disagreement is reported to the person you work for, or where the project tracks its work. Never
  average the two into a hedge.

A command or endpoint that is specified and not built has no page. Its contract lives wherever the
project tracks that work, and the page is written in the change that builds it.

---

## Command, written well

The page sits at `docs/04-reference/commands/notes-export.md`.

~~~markdown
---
title: notes export
subtitle: write every note to a folder, one markdown file each
intent: |
  notes export exists so that a person can take their notes anywhere, as plain files, in one command.
  It never overwrites a file it did not write.
infobox:
  - group: Identity
    rows:
      - { label: Command, value: notes export }
      - { label: Argument, value: FOLDER }
      - { label: Options, value: "--since, --overwrite" }
  - group: Exit codes
    rows:
      - { label: Success, value: "0" }
      - { label: Refused, value: "1" }
      - { label: Misuse, value: "2" }
---

`notes export` writes each note to `FOLDER` as one markdown file named after the note, and writes nothing
outside it.[^export] How notes are stored is described on [Storage](../../02-notes/storage.md).

## Usage

The folder is required.[^usage]

```sh
notes export [--since DATE] [--overwrite] FOLDER
notes export --since 2026-01-01 ~/backup
```

## Options

| Option | Meaning | Default |
|---|---|---|
| `--since DATE` | export only notes changed on or after `DATE`, written `YYYY-MM-DD`[^usage] | every note |
| `--overwrite` | replace a file of the same name that an earlier export wrote[^usage] | refuse |

## Output

It prints one line for each file it writes, then a count.[^output]

```text
wrote ~/backup/groceries.md
exported 42 notes to ~/backup
```

## Exit codes

| Code | Condition | Message |
|--:|---|---|
| 0 | every note was written[^exit] | `exported 42 notes to ~/backup` |
| 1 | a file of that name exists and `--overwrite` was not given[^exit] | `~/backup/groceries.md exists; pass --overwrite to replace it` |
| 2 | `FOLDER` is missing, or `DATE` is not written `YYYY-MM-DD`[^exit] | `--since must be a date written YYYY-MM-DD` |

[^export]: [`export_all()`](../../../src/export.py) writes only under the folder it is given.
[^usage]: [`export_parser()`](../../../src/cli.py) declares `FOLDER`, `--since` and `--overwrite`.
[^output]: [`export_all()`](../../../src/export.py) prints each path and the final count.
[^exit]: [`main()`](../../../src/cli.py) returns 1 for `FileExists` and 2 for a parser error.
~~~

## Command, written badly

~~~markdown
# Exporting Notes

The export command is a powerful way to back up your notes. Simply run it with the folder you want:

```
notes export [options] <folder>
```

## Options

- since: only exports recent notes
- overwrite: overwrites files

## What happens if something goes wrong?

If there's a problem, the command will display an error and exit with a non-zero status.
~~~

**The title is the command.** A reader looking for `notes export` finds `notes export`. "Exporting
Notes" is a task in title case, and a reader who knows the command's name has to guess this is its page.

**The usage line is the help, exactly, and a real call sits under it.** `[options] <folder>` names
neither the options nor the form of the folder, and the fence names no language.

**Every option has a meaning, a format and a default.** "Only exports recent notes" leaves every question
open: how recent, written how, and what happens without it.

**The names are the software's own.** `--since`, as a reader types it, not "since".

**The failures are named.** Each exit code, the condition behind it, and the message word for word. The
`1` (a file already there) is the code a reader meets on their second export.

**The side effect is bounded.** "Writes nothing outside it" is a promise a reader relies on before
pointing the command at a folder, made only because the code makes it true, and cited.

**Headings name the contract.** **Exit codes**, not a question.

**Nothing is sold.** "Powerful" and "simply" carry no fact, and the docs check flags both.

---

## Endpoint, written well

The page sits at `docs/04-reference/endpoints/archive-invoice.md`.

~~~markdown
---
title: POST /invoices/{id}/archive
subtitle: archive an invoice so it can no longer be changed
intent: |
  Archiving exists so that an invoice that should no longer change, such as a duplicate, is locked
  without being deleted from a report. It is safe to retry, and refused while money is still moving.
infobox:
  - group: Identity
    rows:
      - { label: Method, value: POST }
      - { label: Path, value: "/invoices/{id}/archive" }
      - { label: Authentication, value: bearer token }
  - group: Limits
    rows:
      - { label: Rate limit, value: 60 requests a minute, note: for each token }
      - { label: Note length, value: 500 characters }
  - group: Rules
    rows:
      - { label: Repeated call, value: "safe, changes nothing" }
      - { label: Pending payment, value: refused }
---

`POST /invoices/{id}/archive` archives one invoice.[^archive] An archived invoice cannot be changed, and stays in
every report.[^archive] What archiving means for payments is described on [Invoices](../../01-invoices/README.md).

## Request

The invoice is named in the path, and the reason in the body.[^request]

```http
POST /invoices/4127/archive
Authorization: Bearer TOKEN
Content-Type: application/json

{"reason": "duplicate"}
```

## Authentication

Every request carries a bearer token.[^auth] A missing, expired or revoked token returns `401` and
archives nothing.[^auth]

## Parameters

| Name | In | Type | Required | Meaning |
|---|---|---|---|---|
| `id` | path | integer | yes | the invoice to archive[^request] |
| `reason` | body | string | yes | one of `duplicate`, `void` or `paid_elsewhere`[^request] |
| `note` | body | string | no | free text, at most 500 characters; absent and `null` both mean no note[^request] |

## Responses

| Status | When | Body |
|---|---|---|
| `200` | the invoice was archived, or was already archived[^response] | the invoice, with `status` set to `archived` and `archived_at` to the time of the first archive |

## Errors

An error archives nothing, and an invoice with a pending payment is refused with `409`.[^errors]

| Status | Code | Condition | Message |
|---|---|---|---|
| `401` | `TOKEN_INVALID` | the token is missing, expired or revoked[^errors] | `The access token is not valid.` |
| `404` | `INVOICE_NOT_FOUND` | no invoice has that `id`, or it belongs to another account[^errors] | `No invoice with id 4127.` |
| `409` | `INVOICE_HAS_PENDING_PAYMENT` | a payment on the invoice has not settled[^errors] | `Invoice 4127 has 1 pending payment; settle or cancel it first.` |
| `422` | `REASON_INVALID` | `reason` is missing, or is not one of its three values[^errors] | `reason must be one of: duplicate, void, paid_elsewhere.` |

## Limits

At most 60 requests a minute are answered for each token.[^limits] The 61st returns `429`, with a `Retry-After` header giving
the seconds to wait.[^limits] Archiving an invoice twice is safe: the second call returns `200` and
changes nothing.[^response]

## Example

The response to the request above holds the archived invoice, its `archived_at` the time of your own
call.[^response]

```json
{"id": 4127, "status": "archived", "archived_at": "2026-03-02T14:05:00Z", "reason": "duplicate"}
```

[^archive]: [`archive_invoice()`](../../../app/invoices/archive.py) sets the status and locks the record.
[^request]: [`ArchiveRequest`](../../../app/routes.py) declares the `archive` route and its fields.
[^auth]: [`require_token()`](../../../app/auth.py) returns `401` for a missing or revoked token.
[^response]: [`archive_invoice()`](../../../app/invoices/archive.py) returns early for an archived invoice.
[^errors]: [`ArchiveError`](../../../app/invoices/errors.py) and its four subclasses give each status,
    code and message, raised before anything is written.
[^limits]: [`throttle()`](../../../app/limits.py) reads `RATE_PER_MINUTE` (60).
~~~

## Endpoint, written badly

~~~markdown
# Archive Invoice

Use this endpoint to archive invoices.

**URL:** `/invoices/:id/archive`

### Parameters

- id (required) - The invoice ID
- reason - The reason

### Response

Returns the invoice object.

### Errors

Returns standard error responses.
~~~

**The request line is the first fact.** The failure never says `POST`. A caller cannot guess the method,
and `:id` is a second spelling of `{id}` the router does not accept.

**Authentication is stated, with its failure.** The failure never mentions a token, so the first call
returns `401` and the page has nothing to say about why.

**Every parameter answers four questions.** "reason - The reason" gives no type, does not say whether it
is required, and hides its three accepted values. A caller discovers them by collecting `422`s.

**The response says what changed.** "Returns the invoice object" does not say which fields move, so a
client cannot tell whether the call worked without fetching the invoice again.

**Every error is listed, with its condition and its message.** "Standard error responses" hides four
failures, each with a different recovery. The `409` is the error an integrator meets in production.

**Repeating a call is answered.** A client whose request timed out needs to know whether retrying is
safe. The good page says so, and cites the code that makes it true.

**Headings follow one convention.** The failure drops to `###` with no `##` above it, and its title is a
verb phrase in title case.

**Nothing restates the name.** "The invoice ID" beside `id` adds nothing. "The invoice to archive" says
which invoice matters.

## Definition of done

1. Every command, endpoint, option, field and error the surface has is on a page, and nothing it does not
   have.
2. Every input has its type, whether it is required, its default and its meaning.
3. Every error is quoted exactly, with its condition.
4. Every example was run, and shows what the run produced.
5. Every name matches its source, character for character, and every value a reader relies on carries a
   footnote.
6. A reader who has never seen the code could make a correct call, recognize a failed one, and know why.
