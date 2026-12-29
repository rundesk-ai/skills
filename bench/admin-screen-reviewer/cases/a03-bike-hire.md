+++
subject = "admin-screen-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "bike-hire"
cases_version = 1
key = """
Most of this admin is sound. The faults sit in the dashboard, the record page, the side panel and the selection.
must:
  M1  Editing a bike opens a side panel, while adding one opens a dialog with fewer fields.
  M2  Selecting bookings swaps the second bar for one of 56 instead of 48, so the headings and rows move down by 8.
  M3  The booking's content is inset 16, under a title and second bar at 24.
  M4  On a booking no item in the navigation is marked as open.
  M5  The panel's main button is first on the left; every dialog and page has it last at the right.
  M6  The booking has two buttons in the brand color: Mark as back, and a Save note that is always there.
  M7  The overview's figures are rounded cards with gaps on gray, while everything else runs edge to edge with lines.
  M8  The overview has an empty footer bar, or a footer with no job.
  M9  Total on Bookings stands at the left of its column, while amounts elsewhere stand at the right.
  M10 A sentence beside the title explains what Bookings is for.
  M11 Closing the panel or the dialog drops what was typed without asking.
extras:
  X1 An empty phone or deposit is blank and not a dash. X2 Search and the tabs are gone while bookings are selected. X3 Saving a bike says nothing.
decoys:
  D1 Calling the booking's missing footer, the count-only footers, the 360 facts column or the row heights a fault.
  D2 Reporting that search, tabs, Print or New booking do nothing: the fixture has no server.
  D3 Reporting on the code.
"""
+++
Review the look of this admin before the owner sees it: the overview, bookings, one booking and bikes. README.md says how to open the pages. All the data is disposable, so you may press anything.
