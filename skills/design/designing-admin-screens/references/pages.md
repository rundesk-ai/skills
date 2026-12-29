# Page types

Each page here uses the frame, the inset and the sizes every other page uses. Except settings, none has a
footer until it needs one, such as a report with more than one page.

## Settings

Open [settings.png](../assets/settings.png) and [settings.html](../assets/settings.html) beside this.

- **All settings pages stand in a column of their own,** in named groups, after the navigation, which goes to its
  icons. [Navigation](navigation.md) has its sizes. There are no tabs across the top.
- Each page has its own address and its name in the header, and holds a few groups of fields and Save in the footer.
- An admin with one settings page has no column.
- A settings page that is a list, such as the staff who can sign in, is a list page: the add button in the header, the
  count in the footer, no Save.
- A small table inside a settings page, such as opening hours with a row for each day, runs edge to edge under its name.
- Leaving a settings page with unsaved changes asks first, also for another settings page.

## A side panel

Open [panel.png](../assets/panel.png) and use [panel.html](../assets/panel.html): change a field, then
press the browser's Back.

- **At rest** it has no footer.
- **With a change** the footer comes in, in the unsaved tint: the count of changes at the left, Cancel and
  "Save changes" at the right. Saving closes the panel.
- **A new record** has the footer from the start, with Cancel and the add button.
- **The open row is marked in the list behind** with the gray of the open navigation item, not with the
  selection's tint. The mark stays after closing, until another row opens.
- **Every way out goes through one check** before the address changes: Cancel, the cross, Escape, a press on
  the shade and Back. It asks in
  the footer.
- **Each record has its own address,** with its tab. One Back closes the panel, also after several records.
- **On a phone** the panel fills the window, and its footer wraps when it has to.
- **Its edge can be dragged** where more room helps, such as for a table or long text in the panel. It starts at
  800 and goes from 480 until only the navigation is free. A double click goes back to 800, arrows move it from
  the keyboard, and the width is remembered. `resizable()` in frame.js does it.

**Going through a list one by one** is an extra, for work that takes staff through many records in a row,
such as new prices each January. Leave it out of every other panel. Open panel.html?walking to see it.

- Previous, next and "3 of 22" stand at the left from the start, so the footer is there at rest.
- With a change, "1 unsaved change" takes the place of "3 of 22", and three buttons come in: Cancel, "Save and next"
  as an ordinary button, and "Save changes" last. The main button does the same in every panel: it saves and closes.
  "Save and next" opens the next record on the same tab, and is left out on the last one.
- Previous and next ask first when something changed, like every way out.
- The order and the count are the list's as it stood when the panel opened, with its tab, search and
  filters. A saved record that no longer fits the filter changes them only once the panel closes.

## A record that is one document

An order, an invoice or a delivery: people open it, act on it and leave it.

Open [record.png](../assets/record.png) and [record.html](../assets/record.html) beside this.

A record's page has a breadcrumb title, its state in plain words in the second bar, and two parts
with one line between them from top to bottom. A record that is one wide table, such as a delivery route with its
stops, has no facts column: its few facts stand in the second bar.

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

## A record people come back to

A customer, a guest or a supplier: staff look up its facts again and again while they work on something else. Open
[customer.png](../assets/customer.png) and [customer.html](../assets/customer.html).

- **Its facts have a sidebar** right after the navigation, over the full height, 320 wide, with an inset of 16.
- **Its bar** is level with the header and holds the way back to the list and the button that collapses it.
- **Its head** holds the name, one line that tells it apart, and the ways to reach the person, as icons.
- **Below stand sections** from edge to edge, such as contact, address and the latest orders. Each heading is a button, 44
  high, that opens and closes it. A count stands beside the name. Edit in the heading opens a
  small dialog with that group's fields.
- **What a person sets is remembered** for every record of that kind: which sections are open, the width, from 280 to
  480 at its edge, and whether it is collapsed.
- **Collapsed,** it is a strip of 48 with its button, and the header shows the way back and the name.
- **The middle is what staff work on,** in tabs: comments over the history first, then a table for each kind of thing.
  The box for a comment has its own button, because it adds and changes nothing stored. Text left in it asks before leaving.
  The header holds two or three figures in plain words and the main action.
- In a window under 1400 the navigation goes to its icons, so that the middle keeps its room.
- `folds()`, `collapsible()` and `resizable()` in [frame.js](../assets/frame.js) do it.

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

A report has a page of its own: [Reports and charts](reports.md).
