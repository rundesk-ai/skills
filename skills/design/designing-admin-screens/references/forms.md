# Forms

Use [dialog.html](../assets/dialog.html) for a small form, [panel.html](../assets/panel.html) for a big one
and [settings.html](../assets/settings.html) for settings. All three have the same fields.

## The fields

Order them for the person filling the form in, not by the table's columns.

- Fields that belong together share a row: starts with ends, arrives with leaves, date with due. Move a
  field that would come between them.
- Never ask for what the system already knows or works out, such as when a record last changed or how many
  orders a customer has. Show it on the record instead.
- A group of three or five leaves its last places empty. Order it so that related fields still share a row,
  and stretch nothing to fill the gap.
- Three columns are never right for settings: they break four fields into three and one.

Adding and editing use the same form. Steps are only for something people start once and never edit, such as an import.

## Which control

- **On or off:** a switch, in a frame the size of a field. Among fields it lines up with the fields themselves,
  not with their labels, and its label fits on one line.
- **Picking from a set:** checkboxes.
- **Two or three short choices:** radio buttons or a segmented control, the same one of the two across the whole
  admin.
- **More:** a select. With more choices than fit on the screen, a field that narrows them as the person types.

**A switch may sit in a list row** only when flipping it back undoes everything, it changes that row alone, and
no customer sees, pays or receives anything because of it. It saves as it flips. Otherwise it belongs in the
form, behind Save.

**A date** uses the project's date picker, or else the browser's own date field, which shows the date the way the
person's computer does. The example pages have no picker, so they draw it as text.

**Lines in a form,** such as the parts used on a repair, are a table from edge to edge under the fields, with Add in
its heading and the sums as its last rows. In a side panel give them a tab of their own.

## Errors

- Say what is wrong once, under the field. When the form has tabs, mark the tab it is on and open the first one
  with an error.
- Refuse what can't be: an empty name, a second record with the same code, an end before its start.
- Keep what was typed.

## Saving

- Settings keep Save enabled. With nothing changed, pressing it says that there is nothing to save.
- A dialog opens in the middle of the window and keeps its top edge, so an error that appears moves no field
  above it.
