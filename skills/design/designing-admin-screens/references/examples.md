# Examples

Open both pictures of each pair. The weak versions are pictures only, so that no code from them is
copied.

## A list with rows selected

Good: [list.png](../assets/list.png), built by [list.html](../assets/list.html).
Weak: [list-weak.png](../assets/list-weak.png).

| Weak | Good | Why |
|---|---|---|
| The selection's buttons replace the column headings | The footer turns into the selection's bar | The headings stay readable and no column resizes |
| 65 high rows in a boxed table on gray | 44 high rows, edge to edge | 16 rows in view instead of 10 |
| Icons with no names | Names, in groups whose headings stand out from the options | Nobody has to learn ten icons, and the groups can be found at a glance |
| "New product" above the table, search in the header | Main action in the header, search on the second bar | One place to look, on every page |
| A sentence under the title | Nothing | The column headings already show what the page holds |
| "Active" on every row | "Draft" on the one row that differs | A word on every row tells nothing |
| Numbers on the left of their column | Numbers on the right | Digits line up, so sizes compare |
| 0 in stock looks like 340 | "Out of stock" in red, "9 left" in amber | The rows that need work stand out |
| An empty supplier | A dash | A blank looks like a fault |

Then use [list.html](../assets/list.html): tick three rows and press Archive. It acts at once, the rows
say "Archived", the tabs' counts follow, and Undo in the note puts everything back.

## Settings

Good: [settings.png](../assets/settings.png), built by [settings.html](../assets/settings.html).
Weak: [settings-weak.png](../assets/settings-weak.png).

| Weak | Good | Why |
|---|---|---|
| A narrow stack of cards in the middle | Groups from edge to edge, the same on every settings page | Changing pages moves nothing |
| A checkbox pauses checkout, with its effect in gray | A switch, and a warning notice while it is on | Customers can't order, and that must not be missed |
| Fields of three widths, three of them alone on their rows | Every field on the same columns | The eye goes straight down |
| Gray sentences under titles, fields and the checkbox | None, and labels that say it, such as "Retail shipping" | People who work here daily read labels, not sentences |
| Tabs for the settings pages, where the page's actions belong | All pages in a column of their own, in named groups | Every page is in sight, and the header keeps its place for actions |
| Save at the end of the form | Save in the footer, counting unsaved changes | It is always in view, and says what it will save |

## Adding and editing

Good: [dialog.png](../assets/dialog.png), built by [dialog.html](../assets/dialog.html).
Weak: [dialog-weak.png](../assets/dialog-weak.png).

| Weak | Good | Why |
|---|---|---|
| A form of seven fields slides in from the side, over another page's list | A dialog over its own list, the same for adding | A small form needs no panel, and what a person learns once works both times |
| Four field widths, one field to a row | Two columns; related fields side by side | Type and Amount read as one thing |
| A thick ring around the field | The field's border changes color | The border alone shows where typing goes |
| Badges in the title | "Edit" and the record's name | The form already holds the rest |
| Dates as 2026-12-01 | Dec 1, 2026 | People say dates this way |
| Buttons at the left, one of them bare text | Cancel, then the main button, at the right | The same end as every other bar |

Then open a row's menu in [dialog.html](../assets/dialog.html) and press Delete. The question names the
discount and says what happens to the orders that used it.

## A bigger form over its list

[panel.png](../assets/panel.png), built by [panel.html](../assets/panel.html). It has no weak version.
Look at these:

- The panel's header, tabs and footer are level with the page's own bars.
- The footer fills when something changes, and no field moves.
- The count of changes stands at the left, Cancel and Save at the right. At rest there is no footer.
- The open row is gray in the list behind.
- An error stands under its field, with a dot on its tab.

## A report with rows that open

[report.png](../assets/report.png), built by [report.html](../assets/report.html). It has no weak version.
Look at these:

- Each figure in an open day stands under the sum it belongs to.
- The names of days and orders start on one line, also on the day with nothing to open.
- The page has no footer, because everything fits on one page, and Export is an ordinary button.

## One record

[record.png](../assets/record.png), built by [record.html](../assets/record.html). It has no weak
version. Look at these:

- The state reads in plain words in the second bar, with no badges.
- One line divides what the order is made of from the facts about it, and no part sits in a card.
- The totals line up under the Total column, because they are rows of the same table.
- Manage opens a menu with "Cancel order" last, in red, and its confirmation says what will happen.
- The page has one main button and no footer at rest. Typing in the staff note brings in the footer, with
  the count of unsaved changes, Discard and Save.

## A record people come back to

[customer.png](../assets/customer.png), built by [customer.html](../assets/customer.html). It has no weak version. Look at
these:

- The facts stand in a sidebar after the navigation, so they stay in place while the tabs in the middle change.
- Every section of the sidebar runs from edge to edge, and its whole heading opens and closes it.
- Collapse the sidebar: its button stays where it was, and the name moves into the header.
- No sentence explains anything. The only ones on the page are those staff wrote.

## Another project's theme

[theme.png](../assets/theme.png) is the list with dark navigation, a light blue brand color, another font
and rounder corners. Only the first block of variables in [admin.css](../assets/admin.css) changed. The
brand color is too light for white text, so its main button has dark text, and a deeper blue draws the
ticks, the links and the active tab.
