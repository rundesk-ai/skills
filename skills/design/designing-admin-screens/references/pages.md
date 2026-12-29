# Page types

Each page here uses the frame, the inset and the sizes every other page uses. None has a footer until it
needs one, such as a report with more than one page.

## A side panel

Open [panel.png](../assets/panel.png) and use [panel.html](../assets/panel.html): change a field, then
press next, then the browser's Back.

- **At rest** the footer holds previous, next and "3 of 22" at the left, and nothing else. A panel without
  previous and next has no footer at rest.
- **With a change** the footer takes the unsaved tint, the count of changes stands beside "3 of 22", and
  Cancel, "Save and next" and "Save changes" come in at the right. Previous and next keep their place.
- **"Save changes"** is the main button and closes the panel. "Save and next" is an ordinary button that
  saves and opens the next record on the same tab. On the last record both next and "Save and next" are
  disabled.
- **The order and the count** are the list's as it stood when the panel opened, with its tab, search and
  filters. A saved record that no longer fits the filter changes them only once the panel closes.
- **A new record** has no previous, next or count: only Cancel and the add button, from the start.
- **Every way out asks when something changed:** Cancel, the cross, Escape, Back, previous and next. Ask in
  the footer, and send them all through one check.
- **Each record has its own address,** with its tab. Back closes the panel.
- **On a phone** the panel fills the window and its footer wraps: previous, next and the counts first, the
  buttons under them.

## A record

Open [record.png](../assets/record.png) and [record.html](../assets/record.html) beside this.

A record's page has a breadcrumb title, its state in plain words in the second bar, and two parts
with one line between them from top to bottom.

- The header holds one main action when the record's state calls for one, and the rest in a Manage menu.
- The wide part on the left holds what the record is made of: tables such as items, payments and
  history, each under its name. Totals are the table's own last rows, closer together than
  the rest, under their column.
- The part on the right is 360 wide and holds the facts about it, such as customer and delivery, in
  named groups with a line between them. The names in every group share one width, 96 or as wide as the
  longest one needs.
- What needs action, such as a refused order, is a notice at the top of the wide part.
- On a phone the facts come after the first table, and the other tables after the facts.
- A field on the page, such as a staff note, has no Save of its own. Once it differs from what is
  stored, the footer comes in with the count, Discard and Save. Until then the page has no footer and
  keeps its one main button in the header.
- Changing one group of facts, such as the delivery address, opens a small dialog from a button beside
  that group's name. Adding the whole record still uses one form.

## A dashboard

A dashboard answers "how are we doing, and what needs me" in one look.

- The second bar holds the period, such as "This month" and its dates. Offer a short list of periods
  only when people compare them.
- Four figures or so stand in one band from edge to edge, with a line between them and no cards: the name
  at 13 in gray, the number at 24 in weight 600, and one comparison, whose arrow and sign say what its
  color says.
- Below, the wide part holds the latest records and the 360 part on the right holds what needs attention,
  each line a count that opens those records. Zero stays, in gray. Where there is no page to open yet,
  list the records there instead.
- Further tables stand in two equal halves, each under its name, with "View all" on the right.

## A report

A report is a table people check and take away.

- Its filters sit in the second bar, in the same order on every report, and stay in the address.
- Totals stand in the table's last row, in weight 600, and cover every row the filters match, not just
  this page.
- A row that sums up others opens in place to show what its figure is made of.
- Export gives every row the filters match, not just this page. It is an ordinary button, not a filled one.
