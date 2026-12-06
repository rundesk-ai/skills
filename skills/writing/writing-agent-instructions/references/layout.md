# Layout

Read this before writing the Project Layout section. It answers "where is the thing that does X?"
and stops there: a map of the country, not of every street.

## Survey

1. List the top two levels of the tree, the manifests and the build file. Skip generated and
   vendored folders.
2. Find the entry points: what starts the program, serves a request or runs a job.
3. For each area, a folder or module with one job, read its first lines and imports for what it
   owns.
4. Find what only one area does. Prove each with a search: `rg 'database/sql'` hits one folder if
   only the store queries the database. One file that breaks it is named as the exception.
5. Read any existing architecture doc. When it already maps the areas, keep this section to the
   entry points and what the doc misses, and point at it; never restate its wording, because two
   copies of one layout drift apart.

## Write

- **Entry points first:** they are where an agent starts reading.
- **One line per area:** `` `path/`: what it owns``. About ten lines.
- **Code font, no links.** An agent finds a name by search; a link goes stale when the file moves.
- **"Only X does Y"** where the code keeps it, as part of that area's line.
- Past about fifteen areas, move the layout to `CODEMAP.md` with the same shape and one pointer
  line.

## Keep out

- A line per file or function: the tree lists them.
- How an area works inside: that is its code comments or its doc.
- Counts, versions, dates, status.
