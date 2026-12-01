# Infobox

Read this before writing or changing an infobox. The infobox is the page's reference card: a reader
glances at it for the thing's name, the values that govern it and the rules it obeys. It summarizes the
page and **never states a fact the page does not**: every row's value is stated in the text, and cited
there, because the infobox has no citations of its own. The docs check warns on a row the text never
states, or states without a citation. **Write each row from the sentence that states it**, never the
other way round: a label or value pasted into the text only to match is a sentence that states nothing.

It is written in the front matter. Rundesk draws it beside the page on a wide view and above the text on
a narrow one; GitHub shows the front matter, infobox included, as a table at the top of the file. Both
draw a value as plain text, which is why rows stay short.

## Contents

Rows come in groups, most often these three, in this order:

| Group | Holds | Rows, for a page about sessions |
|---|---|---|
| **Identity** | The names a person uses to find, run or change the thing, exactly as typed | Cookie · session_id; Setting · session.timeout |
| **Values** | The figures that govern it: limits, defaults, durations, counts | Expiry · 30 minutes; Size limit · 4 kB |
| **Rules** | Its core logic, each as a phrase: what it refuses, what always happens | Overflow · refused, never truncated; Signing out · this device only |

- **A named thing opens with its name**: a page about a command, a setting or a service starts with a
  **Name** or **Command** row giving it exactly, so a reader who knows it recognizes the page.
- **Identity holds the names a person uses**, never a function, class or internal id; those belong in
  the footnotes.
- **A group is named for what it holds**: Identity, Values, Rules, or something more precise when every
  row shares it, such as **Limits**, **Defaults** or **Exit codes**. Never "Info", which names nothing.
- **Two to eight rows in all.** More is the page again, as a table.
- **Leave out** what a reader never looks up, a value that needs a sentence, and a thing the subject does
  not do: a row for an absent feature is a gap list in the most visible place on the page.

## Labels and values

A label names a property and its value gives it, so the pair reads as a statement: "Expiry · 30 minutes"
is *the expiry is thirty minutes*.

- **A label is a noun phrase in sentence case**: Name, Expiry, Size limit, Default port. Never a verb
  ("Expires"), a question ("How long it lasts") or a clause. Singular for one value, plural for a list.
- **A label never opens with This, That, These, Those, Our or Here**: "This site" is **Domain**.
- **A value is a name, a figure or a short phrase**, with no full stop: a name exactly as typed, a figure
  with its unit, a rule as a phrase, a list separated by commas.
- **Never a hedge or a bare yes.** A value of only yes, configurable, varies or depends gives a reader
  nothing to check, and the docs check flags it. Give the default or the condition, or drop the row.
- **A `note`** is the single clause that stops a value being misread, such as "after the last request".
  Never a second value.
- **No markdown in a value.** Backticks, links and bold show as written, so a value is plain text; a
  reader follows a link from the text.
- **One property, one label, on every page.** If one page says Command, no page says "Run with".

## Format

YAML front matter, the infobox a list of groups, each with `group` and `rows`; each row has `label` and
`value`, and may have `note`:

```yaml
---
title: Sessions
subtitle: expiry, size limit and signing out of one device
infobox:
  - group: Identity
    rows:
      - { label: Cookie, value: session_id }
      - { label: Setting, value: session.timeout }
  - group: Limits
    rows:
      - { label: Expiry, value: 30 minutes, note: after the last request }
      - { label: Size limit, value: 4 kB }
  - group: Rules
    rows:
      - { label: Overflow, value: "refused, never truncated" }
      - { label: Signing out, value: this device only }
---
```

The same groups in TOML (`+++`) front matter, which Rundesk reads and GitHub shows as raw text:

```toml
[[infobox]]
group = "Limits"
rows = [
  { label = "Expiry", value = "30 minutes", note = "after the last request" },
  { label = "Size limit", value = "4 kB" },
]
```

YAML traps, each of which changes or drops a row without an error on the page:

- **A value holding a comma, a colon, a `#`, or starting with a symbol is quoted**, so it stays one value:
  `value: "refused, never truncated"`. Inside `{ }`, an unquoted comma ends the value.
- **A value that looks like a number or a boolean is quoted** when its text matters: `"1.10"` stays
  1.10, where `1.10` becomes 1.1; `true` and `false` are drawn as yes and no.
- **Only the list shape is an infobox.** A map such as `infobox: { Identity: { Cookie: session_id } }` is
  ignored.
- **A row with no `label` or no `value` is left out**, and a group with no rows with it.
- **A block that does not parse is shown as text** at the top of the page, and the docs check warns on
  it, as it does on an infobox of the wrong shape.

## Last pass

1. **Read the infobox alone.** Each row reads as a statement a reader could check.
2. **Find each row in the text.** Its fact is stated there, in a sentence carrying the footnote to the
   code that sets it.
3. **Read the labels across the page's siblings.** One property has one label everywhere.
4. **Parse the front matter**, in Rundesk or with any YAML parser, and count the rows read against the
   rows written.
