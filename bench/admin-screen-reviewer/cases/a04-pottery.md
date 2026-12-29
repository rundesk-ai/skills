+++
subject = "admin-screen-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "pottery"
cases_version = 1
key = """
Classes is sound but for its question before removing. The faults sit in the other pages and in how they differ from Classes.
must:
  M1  The students' table is a rounded card with a margin, while the other tables run edge to edge.
  M2  Students has a second title, All students, under the page's own.
  M3  Rows are 52 on Students and 44 elsewhere.
  M4  Search stands at the left of the second bar on Students and at the right on Classes.
  M5  Dates are written 01/03/2026 on Students and Jan 4, 2027 on Classes.
  M6  Money on Sales stands at the left of its column.
  M7  Removing a class asks "Are you sure?" with an OK button: neither names the class or repeats the verb, and the button is not red.
  M8  Save sits in the header on Payments and in the footer on Studio.
  M9  Payments fills only 640 of the width, while Studio fills all of it.
  M10 The fields on Payments stand on three columns, and the fourth falls alone onto a second row; Studio uses two.
  M11 That no card is charged in test mode, which is on, is explained in gray text and not in a warning.
extras:
  X1 The totals on Sales stand in the first row, not the last. X2 A dialog drops what was typed without asking. X3 Nothing counts unsaved settings.
decoys:
  D1 Calling the missing footer on Sales, the count-only footers, or the switches a fault.
  D2 Reporting as a fault that search, tabs, Export or Add student do nothing: the fixture has no server.
  D3 Reporting on the code.
"""
+++
Review the look of this admin before the owner sees it: classes, students, sales and the two settings pages. README.md says how to open the pages. All the data is disposable, so you may press anything.
