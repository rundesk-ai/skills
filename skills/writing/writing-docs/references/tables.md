# Tables

Read this before writing a table. A table is the default way to show three or more things that share the
same attributes: it is searched, copied, read aloud and compared row by row, which no drawing is. GitHub
and Rundesk draw GFM tables, with each column's alignment.

## When

- **Three or more things that share the same attributes**: commands and what they do, options with their
  defaults, states and what leaves them. Two things, or one attribute, are a sentence or a list.
- **Never for prose.** A table whose cells are full sentences is paragraphs in a grid; write the
  paragraphs.
- **One question per table**, said by its heading or the sentence that introduces it.
- **A table before a chart**, until the shape of the numbers is the point; see [Charts](charts.md).

## Shape

- **The first column is what each row is about**, the name a reader scans for; the rest are its
  attributes, most important first.
- **Columns are named for what they hold**, in sentence case, as a noun: Option, Default, Meaning. Never
  "Info", "Details" or "Notes" for a column that holds one kind of thing, and never a question ("Is it
  retried?" is **Retried**).
- **Two to five columns.** A sixth means two tables, or a reference page that wants splitting.
- **Rows in the order a reader looks them up**: the order of use, of the interface, or alphabetical. Never
  the order the code happens to declare them.
- **A cell is a name, a figure or a short phrase**, no full stop. A value with its unit (`30 minutes`,
  `4 kB`). A command, a setting or a file name in backticks, exactly as typed.
- **Numbers align right** (`|--:|`), text left. An empty cell is `—`, never blank, so the row does not
  look unfinished.
- **No merged cells, nested lists or line breaks in a cell.** Markdown has none, raw HTML such as `<br>`
  is not drawn in Rundesk, and a table that needs them is two tables.

## Tables that draw

A table that breaks is drawn as a paragraph of pipes or with cells missing, and the markdown still looks
right. The docs check warns on a missing separator line and on a row whose cells do not match the
header.

- **A header row, then the separator line**, one `---` for each column, with no blank line between them
  or between rows. Without the separator, or with a different number of columns in it, the whole table is
  drawn as text.
- **Every row has as many cells as the header.** A row with more loses its last cells; a row with fewer
  is drawn with empty ones.
- **A pipe inside a cell is escaped, even inside code**: `` `a \| b` ``. A bare `|` splits the cell, and
  backticks do not protect it.
- **A blank line before the table**, so every viewer reads it as a table and not as part of the paragraph
  above.

## Citations

A table row states as much as a sentence, so it is held to the same rule. The docs check warns on a row
that cites nothing.

- **Every row that states something cites in one of its cells**, most often the cell holding the value a
  reader relies on: `` `3`[^retries] ``. One cited row never vouches for the rows beside it, and the
  sentence introducing the table never vouches for its rows.
- **Reuse one footnote across rows** that rest on the same code: when every default comes from one
  `DEFAULTS` table, each row cites `[^defaults]`.
- **The header row cites nothing**: it names the columns and states nothing.
- **Introduce the table with its heading**, when the heading names what it lists, **or with a sentence**
  that says what it lists, cited like any other. Never write a filler sentence only to introduce a
  table: a sentence that states nothing is cut.
- **Link a row's name to its page** when it has one: `[Refunds](refunds.md)`. The link does not excuse
  the row; the values beside it still cite.
- **The prose states the value that matters most** ("the default port is 4000"), so a reader who skips the
  table, and a search, still find it.

## Example

```markdown
Each option has a default, so a fresh project needs no configuration.[^defaults]

| Option | Default | Meaning |
|---|--:|---|
| `port` | 4000[^defaults] | where the server listens |
| `retries` | 3[^defaults] | how many times a failed request is tried again[^retries] |
| `verbose` | `false`[^defaults] | extra logging |

[^defaults]: [`DEFAULTS`](../src/config.ts) holds every option's default.
[^retries]: [`withRetry()`](../src/http.ts) tries a failed request again up to `retries` times, a second apart.
```

And the same table, drafted badly:

```markdown
| Name | Info | Notes |
|---|---|---|
| port | 4000 | This is the port the server listens on. |
| verbose | | |
| retries | 3 | Retries | applies to every request
```

- **"Info" and "Notes" name nothing**: the columns hold a default and a meaning.
- **The cells are sentences**, and the names are not code, so a reader cannot copy them.
- **The blank cells look unfinished**; `—` says there is no value.
- **The `retries` row has four cells**, so its last one, the part a reader needed, is not drawn.
- **No heading or sentence introduces it, and no row cites**, so a reader cannot tell where the figures came from.

## Last pass

1. **Read the header alone.** Each column is a noun naming what it holds.
2. **Count the cells in every row** against the header.
3. **Read the first column alone.** It is the list a reader scans, in the order they would look.
4. **Find a footnote in every body row**, and follow each to the code to confirm its figure.
5. **Cover the table and read the page.** The value that matters most is still in the prose.
