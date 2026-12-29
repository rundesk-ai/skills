# Actions

Use [list.html](../assets/list.html): tick three rows, press Archive, then Undo. In
[dialog.html](../assets/dialog.html), delete a discount from its row's menu.

## Undo, or a question

| The action | Do this |
|---|---|
| Undo can bring back everything, also outside the screen | act at once, on one row or on many, with Undo in the note |
| It charges, sends or prints | ask first; the main button keeps the brand color, because nothing is lost |
| It deletes or loses something for good, and Undo can't restore it | ask first, with a red button |
| Customers notice it, and it can be reversed but not undone in one press | ask first, and say what they will notice; the main button keeps the brand color |

Every action on many rows has Undo or asks first, whatever
it does: six hundred wrong rows are hard to find again.

- **A question about many rows gives the number that will really change:** "Ship 18 orders?" when 640 are
  ticked and 18 are ready.
- **A delete question says what happens to what depends on the record:** "Its 40 products stay, without a
  category." When it needs an amount, a reason or a new place for them, those fields go in the same dialog,
  and the button says the amount.
- **After an action,** bring everything that names or counts the record up to date: the tabs' counts, the other
  lists, the invoice a deleted payment belonged to.

## When Undo is pressed

- The note keeps its Undo until the undo has worked. When it failed, the note says what it is about: "177
  products archived. Not undone, try again."
- An undo never puts the old state over what someone has changed since. When it skipped a row, it says so: "175
  of 177 products are back. 2 were changed since." A full undo needs no note.

**A text people must read before they act,** such as the reason for a refund, wraps to two lines in a row of 56.

## Saying what happened

- A short note at the bottom right says what changed. One thing goes by its name, "Beetroot seed, Boltardy archived",
  because three notes that say "1 product archived" don't show which Undo is whose. Only several are counted. It leaves after five seconds, or ten when it carries Undo.
- Notes stack: the newest in front, older ones showing behind it, all 360 wide. Each is a light
  card with an icon for done or failed, the words, Undo where there is one, and a cross. Under the pointer or the
  focus they fan out, and time stands still for all of them.
- Of more than three, the oldest plain one leaves first, never one with Undo or a failure.
- With no footer the stack stands as far from the bottom edge as from the side. A footer that comes in lifts it in the
  same movement, so no button is covered, and lets it down again. In a panel it stands above the panel's own footer, and it outlives the panel.
- Closing a note from the keyboard hands the focus to the next one, or back to where it came from. An undo that
  fails after its note was closed brings the note back.
- When saving fails, put the control back, keep what was typed, and leave a note with the reason until it is
  closed.

## A button at work

A button that takes time shows a real spinner in its icon's place, or in its label's when it has no icon. Its
width, its color and its name stay, and it takes no second press. The spinner shows with the
press, because a wait before it feels like a press that didn't count. Once shown it stays for 300 ms, so that quick
work doesn't flicker, but nothing waits for it. Under Reduced Motion it pulses.

A dialog stays open while its action runs, with Cancel and Escape off, because what was sent can't be stopped. Then
close it and leave a note. When the action goes to several people one after another, consider marking each as done
in the dialog, and keeping those that failed in view.

## The keyboard and the right click

People who work in a list all day expect it to answer like a desktop app. `listKeys()` in
[frame.js](../assets/frame.js) does this for a table body.

| Press | What happens |
|---|---|
| Tab | the list is one stop, and the focus is on a row, so that a screen reader says which |
| Arrows, Home, End | move from row to row |
| Shift with an arrow or a click | extends the selection |
| Space, Enter | ticks the row, opens its name |
| Shift F10 or a right click | opens the row's menu, a right click at the pointer |
| Escape | goes one step back: help, menu, dialog or panel, selection, search |
| Cmd K or Ctrl K | goes to the search |

- The keys work on the rows only while the list has the focus, never while someone types.
- The menu is the same behind ⋯, a right click and every part of the row, its name included. It has the same order on
  every list: Open and "Open in new tab", or Edit where the name opens a form, then the rest, a line, and what takes
  the record away. A list whose rows have no menu keeps the browser's.
- On text someone had selected, and in a field, the browser keeps its own menu. A Mac selects the word under a right
  click by itself, which doesn't count.
- What people press is not text to select: buttons, tabs, bars, headings of columns, the navigation. What they
  copy is: cells, facts, and the title of a record.

## Widths, order and files

- **A column gets wider at the right edge of its heading,** from 80 to 800, or to its own width where that is more. The
  other columns keep theirs, so the table grows and scrolls, and the last column takes what is left. A double click goes back, and Shift with left or right on the heading does it from the
  keyboard. The edges are no stops for Tab. `resizableColumns()` in [frame.js](../assets/frame.js) does it.
- **What a person set stays, for each list.** Column widths, the order, the rows per page and folded
  sections stay for good. The tab, the
  filters and opened rows stay while the browser's tab lives. The search word never does. An address that says
  something wins, or a shared link would show each person something else. Back returns to the same scroll position.
- **Rows that have an order are dragged by a grip,** with a line where they will land. The keyboard can move them too.
  A "Move up" in a menu doesn't replace dragging. Take a proven library for it, such as dnd kit
  in React or SortableJS without a framework. Save the new order at once, with Undo.
- **Files can be dropped** where they are chosen, several at once, each with its own progress.

## Many entries behind a button

A menu holds about ten entries. More than that, such as the columns of a wide table, open in a panel under the button:

- At the top stand its name, how many are on, such as "7 of 30", and what sets everything back.
- A search comes next, and it stays in view while the entries scroll.
- The entries stand in named groups, with what is on first. Ticking one while a search is on moves nothing.
- It has a foot only when a choice has to be applied.

A list with many columns has a Columns button, last in the second bar. The name is always shown. What a person ticks is
theirs, remembered in their browser, and never leaves on a narrow window: the table scrolls. To hide a column, put a class
on its cells and its `<col>`, then call the function `resizableColumns()` returned. An export takes every row the tab, the
search and the filters match, on all pages, with every column.

## Words that belong together

A button and the one that takes it back use one pair of words, the same in the whole admin. Where the project has a
naming guide, follow it. Otherwise:

| Does | Takes back |
|---|---|
| Add, for what belongs to another thing, such as a tag | Remove |
| Add, for a record of its own | Delete |
| Archive | Restore |
| Open | Close |
| Show | Hide |
| Expand | Collapse |
| Turn on | Turn off |
| Select | Clear |
| Increase | Decrease |
| Approve | Decline |
| Start | Finish |

## Copying

A copy button shows a check in its icon's place for two seconds, and no note. `data-copy` in
[frame.js](../assets/frame.js) does it. When copying fails, a note says so.

## A number being counted anew

While a count or a total is on its way, the old number stays in its place in gray with a spinner beside it, from the first
moment. The new one takes the same place, so nothing moves.

## The search box tells the truth

The box and the filters always say what the list shows. [list.html](../assets/list.html) keeps the tab, search, filters,
order and page in the address, and draws everything from it. Do the same, so that a link or Back changes
them together. Where a list has tabs, say in the
empty state which tab was searched, and consider a button that searches all of them. A box that still says "fork" over all 177 rows lets someone archive the lot.
