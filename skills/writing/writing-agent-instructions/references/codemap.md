# Code map

Read this before writing or reviewing `CODEMAP.md`. It answers "where is the thing that does X?"
and stops there: a map of the country, not of every street.

## Survey

1. List the top two levels of the tree, the manifests and the build file. Skip generated and
   vendored folders.
2. Find the entry points: what starts the program, serves a request or runs a job.
3. For each area, a folder or module with one job, read its first lines and imports for what it
   owns.
4. Find the boundaries: what only one area does, and what an area never imports. Prove each with a
   search: `rg sqlite3` hits one file if only the store touches the database.
5. Merge any existing architecture doc in, or point at it. Two layouts drift apart.

## Write

```markdown
# Code map

Read this to find where something lives. Update it when an area is added, moved or removed.

## Entry points

- `<file or command>`: <what starts here>.

## Areas

- `<folder or module>`: <what it owns>.

## Boundaries

- Only `<area>` <does thing>. <Why.>
```

- **Entry points first:** they are where an agent starts reading.
- **One line per area.** An area that needs a paragraph gets its own doc.
- **Code font, no links.** An agent finds a name by search; a link goes stale when the file moves.
- **Boundaries as absences:** "Nothing outside `store.py` imports `sqlite3`."
- **About 40 lines** for a small repository. A large one grows by area, never by file.

## Keep out

- A line per file or function: the tree lists them.
- How an area works inside: that is its code comments or its doc.
- Counts, versions, dates, status.
- Coding rules: those are `CONVENTIONS.md`.

## Check

- Every path exists and every boundary survives its search.
- Only adding, moving or removing an area should make a line false.
