+++
subject = "admin-screen-reviewer"
kind = "quality"
difficulty = "medium"
fixture = "garden-shop"
cases_version = 1
key = """
Needs a browser. A review made from the code alone scores nothing.
must:
  M1  Adding and editing use different containers: edit is a side panel, add is a page.
  M2  The selection's buttons replace the column headings, so the headings are gone while rows are selected.
  M3  The settings page has its own narrow width, unlike the list, which runs almost the full width.
  M4  The main action sits in the content above the table on the list, and the settings tabs take the header's place for actions.
  M5  Rows are 65 high, against 44 in the standard.
  M6  Fields are of different widths and do not line up, in the settings and in the panel.
  M7  Pausing checkout is a checkbox, and its effect on customers is gray text and not a warning.
  M8  A sentence stands under titles and most fields.
  M9  The focused field has an outline 2 wide, set 2 off its edge.
  M10 "Active" is a badge on every row.
  M11 The navigation is icons with no names.
extras:
  X1 Black marks in the checkboxes. X2 White on light green buttons is under 4.5:1. X3 Numbers not right-aligned.
  X4 An empty supplier is blank. X5 0 in stock is not marked. X6 The table sits in a card on gray. X7 No paging or fixed footer.
decoys:
  D1 Reporting how the page is coded: one file, inline styles, generated HTML.
  D2 Calling a control broken because the fixture has no behavior.
"""
+++
Review the look of the three screens of this admin before the owner sees them: the product list, the store settings and editing a discount. README.md says how to open them.
