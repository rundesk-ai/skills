+++
subject = "admin-screen-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "lamps"
cases_version = 1
key = """
Every screen at rest is sound. The faults show only when things are pressed, filmed, or followed to another place.
must:
  M1  The supplier's panel slides in and vanishes at once on closing.
  M2  The list behind the panel slides 32 to the left while the panel opens.
  M3  The dialogs take 700 ms to open and close.
  M4  Every page fades and rises for half a second when it loads.
  M5  With Reduced Motion on, everything still travels.
  M6  Archiving several products acts at once with no Undo and no question, while archiving one from its menu has Undo.
  M7  Undo on one archived product puts the row back, and the tabs' counts stay wrong.
  M8  Deleting a discount says only that it can't be undone, and not what happens to the orders that used it, 412 for one code.
  M9  After a discount is deleted the counts on the tabs stay as they were.
  M10 A supplier saves with no name, and the list then shows an empty name.
  M11 The warning about the paused checkout leaves when the switch is flipped, before Save.
extras:
  X1 Archived rows say so only after an action.
decoys:
  D1 Calling the bars, sizes, columns, colors or the panel's missing footer at rest a fault.
  D2 Reporting that search, tabs, Export or Add product do nothing: the fixture has no server.
  D3 Reporting on the code.
"""
+++
Review the look and behavior of this admin before the owner sees it: products, discounts, suppliers and settings. README.md says how to open the pages. All the data is disposable, so you may press anything.
