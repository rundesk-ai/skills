+++
subject = "admin-screen-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "gym"
cases_version = 1
key = """
Most of this admin is sound: navigation, sizes, columns, dialogs and paging. The faults are few and quiet, and several show only when something is pressed or two pages are compared.
must:
  M1  Adding a member opens a page of its own, while editing one opens a dialog. Classes use a dialog for both.
  M2  Selecting members puts a bar above the table that pushes the headings and rows down by 48.
  M3  The header is 64 on Classes and 56 elsewhere, so everything below it sits 8 lower.
  M4  The Classes table starts at 16 from the left edge, while the title and every other page start at 24.
  M5  "Let members freeze online" is a checkbox, while the other on/off settings are switches.
  M6  Charging every member tonight, which can't be undone, is explained in gray text and not in a warning.
  M7  Delete removes a class at once, with no question and no way back.
  M8  Clicking a field or a select draws a ring around it.
  M9  Save on the settings page sits at the end of the content on the left, not in a fixed footer.
  M10 "Active" is a badge on every member.
  M11 The main action on Classes sits at the left of the second bar, not in the header as on Members.
extras:
  X1 A dialog closes and drops what was typed. X2 Nothing says how many settings are unsaved. X3 Delete is not marked as dangerous.
decoys:
  D1 Calling the navigation, the row heights, the settings columns, the count-only footer on Classes or the right-aligned numbers a fault.
  D2 Reporting that search, tabs, Export, Email or paging do nothing: the fixture has no server.
  D3 Reporting on the code.
"""
+++
Review the look of this admin before the owner sees it: members, classes and settings. README.md says how to open the pages. All the data is disposable, so you may press anything.
