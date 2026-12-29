# Page types

Each page here uses the frame, the inset and the sizes every other page uses. None has a footer until it
needs one, such as a report with more than one page.

## A side panel

Open [panel.png](../assets/panel.png) and use [panel.html](../assets/panel.html): change a field, then
press the browser's Back.

- **At rest** it has no footer.
- **With a change** the footer comes in, in the unsaved tint: the count of changes at the left, Cancel and
  "Save changes" at the right. Saving closes the panel.
- **A new record** has the footer from the start, with Cancel and the add button.
- **The open row is marked in the list behind** with the gray of the open navigation item, not with the
  selection's tint. The mark stays after closing, until another row opens.
- **Every way out asks when something changed:** Cancel, the cross, Escape and Back. Ask in the footer, and
  send them all through one check, before the address changes.
- **Each record has its own address,** with its tab. Back closes the panel.
- **On a phone** the panel fills the window, and its footer wraps when it has to.
- **Its edge can be dragged** where more room helps, such as for a table or long text in the panel. It starts at
  800 and goes from 480 until only the navigation is free. A double click goes back to 800, arrows move it from
  the keyboard, and the width is remembered. `resizable()` in frame.js does it.

**Going through a list one by one** is an extra, for work that takes staff through many records in a row,
such as new prices each January. Leave it out of every other panel. Open panel.html?walking to see it.

- Previous, next and "3 of 22" stand at the left from the start, so the footer is there at rest.
- With a change, "1 unsaved change" takes the place of "3 of 22", and Cancel and "Save and next" come in. It
  is the only Save button, and opens the next record on the same tab. On the last record next is disabled
  and the button says "Save changes".
- Previous and next ask first when something changed, like every way out.
- The order and the count are the list's as it stood when the panel opened, with its tab, search and
  filters. A saved record that no longer fits the filter changes them only once the panel closes.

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
- On a phone the title keeps an arrow back to the list, and the facts come after the first table, and the other tables after the facts.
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

Open [report.png](../assets/report.png) and use [report.html](../assets/report.html): press a day.

A report is a table people check and take away.

- Its filters sit in the second bar, in the same order on every report, and stay in the address.
- Totals stand in the table's last row, in weight 600, and cover every row the filters match, not just
  this page.
- A row that sums up others opens in place to show what its figure is made of. An arrow before its name
  turns as it opens. What opens has the same columns, so each figure stands under its sum. It sits on the
  gray of the table's header. Several can stay open, so that two can be compared, and a row with nothing
  to show has no arrow.
- Export, when the brief asks for it, gives every row the filters match, not just this page. It is an ordinary
  button, not a filled one.
