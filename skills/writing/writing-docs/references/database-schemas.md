# Database schemas

Read this when a project stores data in a database: setting up its docs, changing a migration, or
reviewing its docs. **A project with a database documents its whole schema as entity diagrams**,
because the schema is the map everyone working in the project needs and no other page draws it: a
teammate sees how the data joins without opening the migrations, an agent checks a query against
it, and the person who owns the project sees what it stores. Rundesk draws an `erDiagram` as a
database tool does, each table a card with its keys, columns and types, so the page is something a
person uses to visualize their database, not a decoration. A project is not exempt because its docs
are small: a schema page is often the most read page a project has.

## Where it lives

- **One schema page per database**, in the section about how the project stores its data, such as
  `docs/04-storage/schema.md`, or on that section's `README.md` when the section is small. Its title
  names the database ("Database schema"), and its lead says which database it is and where the
  migrations are. A project with several databases gives each its own page.
- **Link it from every page that describes stored data.** A feature's page may draw its own small
  diagram of the tables it touches, named in the page's words with only the columns a person meets,
  as [Flowcharts and diagrams](flowcharts.md#kind) describes. **Every table and every column, in the
  database's own spelling, is the schema page's rule alone.**

## What to draw

**Every table and every column of the current schema.** A diagram missing tables misleads more than
none, because a reader trusts it as the whole.

- **Read it from the code, never from memory**: the migrations in order, the schema file the project
  keeps (Prisma's `schema.prisma`, Rails' `db/schema.rb`, Django's models), or the live schema the
  project's tools print (`.schema` in SQLite, `\d` in Postgres, `SHOW CREATE TABLE` in MySQL).
- **Names as the database spells them**, in its case. A schema-qualified table is written with its
  schema (`public.users`).
- **One row per column**, as `type name`, then its keys and a quoted comment:
  - **the type as one word**, as the database declares it: `bigint`, `varchar(255)`,
    `numeric(10,2)`, `text[]`. **Mermaid rejects a type with a space**, and the whole diagram then
    fails to draw, so write `double precision` as `double_precision` and
    `timestamp with time zone` as `timestamptz`;
  - `PK`, `FK` or `UK`, comma-separated when a column has two (`PK, FK` in a join table);
  - `"NOT NULL"` or `"nullable"` on **every column outside the primary key**, so a reader never has
    to guess which an unmarked column is. Rundesk shows `NOT NULL` as written and `nullable` in
    brackets after the type. Add a default or a check only when a reader needs it:
    `"NOT NULL, default 'draft'"`.
- **One relationship line per foreign key**, labelled with the column that holds it, drawn from the
  table it points at to the table holding it, with the cardinality the constraint allows at each end.
  A composite key's label is quoted: `"partner_id, region"`.
  - A nullable foreign key makes the parent's end zero or one.
  - A unique foreign key makes the child's end zero or one.
  - An ID the code joins on with no constraint in the database is a dotted line (`..`), so a reader
    knows the database will not stop an orphan.

| Cardinality, at each end | Left end | Right end |
|---|---|---|
| exactly one | `\|\|` | `\|\|` |
| zero or one | `\|o` | `o\|` |
| zero or many | `}o` | `o{` |
| one or many | `}\|` | `\|{` |

## Areas and colors

**Group the tables into areas**: tables that serve one part of the product and join mostly to each
other, such as `billing`, `leads` and `auth`. Name each in the people's words, in lower case with
underscores. **In Rundesk, use at most eight areas**: its Docs view has eight area colors, and a ninth area
takes the first one's color, so the legend can no longer tell them apart.

- **Tag every table with its area by `class` lines, written last**, one line per area:
  `class invoices,payments billing`. A `class` line is ignored for any table Mermaid has not yet
  seen, and the diagram then draws that table neutral without an error; written after every
  relationship line and table, it always applies. A table may instead be tagged where it is first
  written, as `invoices:::billing`.
- **Never write colors** (`classDef`, `style`). Rundesk gives each area one color, the same on
  every card of that area in a diagram, and names the areas in a legend above it, in the order their
  tables are first mentioned, relationship lines included. Other viewers draw the diagram with their
  own Mermaid, without the area colors.
- **Leave a table untagged only when it belongs to no area**, such as a settings table. It draws
  neutral.

## Organizing a large schema

- **Up to 30 tables, one diagram** of the whole schema, so a reader sees every join at once.
- **Past 30, an overview and one diagram per area.**
  - The overview draws every table with its key columns only (`PK` and `FK`), tagged by area.
  - Each area's diagram, under a heading naming the area, draws its tables with every column, plus
    the tables its foreign keys reach in other areas, key columns only, tagged with their own area.
  - The colors follow each diagram's own order, so the same area can take another color on another
    diagram; the legend is what names it.
- **Write the relationship lines first, then the tables, then the `class` lines**, so a reader of
  the raw file finds each part in one place.

## Keeping it true

- **Change the diagram in the same change as any migration** that adds, drops or renames a table,
  column, key or constraint, and **add every new migration to the citation**. A cited migration that
  changes makes the docs check flag the page as stale; a new one is cited nowhere until you add it.
- **The sentence introducing each diagram cites the migrations** that create its tables, as footnotes
  linking each migration file and naming its tables.
- **Check it against the schema before finishing**: count the tables, and each table's columns, in
  the diagram against the migrations or the live schema. A missing column is the commonest error.

## Example

````markdown
Billing stores the invoices for each partner and the payments against them, created by
`0007_invoices.sql` and `0009_payments.sql`.[^billing]

```mermaid
erDiagram
    partners ||--o{ invoices : partner_id
    invoices ||--|{ invoice_lines : invoice_id
    invoices ||--o{ payments : invoice_id
    deliveries |o..o{ invoice_lines : delivery_id
    partners {
        bigint id PK
        varchar name "NOT NULL"
    }
    invoices {
        bigint id PK
        bigint partner_id FK "NOT NULL"
        varchar number UK "NOT NULL"
        timestamptz issued_at "nullable"
    }
    invoice_lines {
        bigint invoice_id PK, FK
        smallint line_no PK
        bigint delivery_id "nullable"
        bigint amount_cents "NOT NULL"
    }
    payments {
        bigint id PK
        bigint invoice_id FK "NOT NULL"
        bigint amount_cents "NOT NULL"
        timestamptz paid_at "NOT NULL"
    }
    deliveries {
        bigint id PK
        varchar status "NOT NULL"
        timestamptz delivered_at "nullable"
    }
    class partners,invoices,invoice_lines,payments billing
    class deliveries delivery
```

[^billing]: [`0007_invoices.sql`](../../migrations/0007_invoices.sql) creates `partners`, `invoices`
    and `invoice_lines`; [`0009_payments.sql`](../../migrations/0009_payments.sql) creates `payments`;
    [`0005_deliveries.sql`](../../migrations/0005_deliveries.sql) creates `deliveries`.
````

## Last pass

- [ ] The page draws every table and every column of the current schema, counted against the code.
- [ ] Each type is one word as the database declares it, and every column outside the primary key is
      marked `"NOT NULL"` or `"nullable"`.
- [ ] Each foreign key is a relationship line labelled with its column, each end's cardinality is
      what the constraint allows, and each unconstrained join is dotted.
- [ ] Every table is tagged with one area by `class` lines written last (at most eight in
      Rundesk), and no color is written.
- [ ] The sentence before each diagram cites every migration that creates its tables.
- [ ] Every page about stored data links the schema page.
