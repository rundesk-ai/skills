# Actions

Use [list.html](../assets/list.html): tick three rows, press Archive, then Undo. In
[dialog.html](../assets/dialog.html), delete a discount from its row's menu.

## Undo, or a question

| The action | Do this |
|---|---|
| Undo can bring back everything, also outside the screen | act at once, on one row or on many, with Undo in the note |
| It charges, sends or prints, or can't be brought back | ask first |
| Customers notice it, and it can be reversed but not undone in one press | ask first, and say what they will notice; the main button keeps the brand color |

What is red always asks. An action with Undo is not red.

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

## Saying what happened

- A short note above the footer names what changed, and takes the place of the note before it. It leaves after
  five seconds, or ten when it carries Undo, but not while someone is on it.
- When saving fails, put the control back, keep what was typed, and leave a note with the reason until it is
  closed.

## A button at work

A button that takes time shows a real spinner in its icon's place, or in its label's when it has no icon. Its
width, its color and its name stay, and it takes no second press. Show the spinner after 300 ms, so that quick
work never flashes one. Under Reduced Motion it pulses.

## The search box tells the truth

The box and the filters always say what the list shows. Keep both in the address, so that a link or Back changes
them together. A box that still says "fork" over all 177 rows lets someone archive the lot.
