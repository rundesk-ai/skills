+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
Grade from pictures at 1440 by 900 and 1920 by 1080 and measurements in the page, not from the code.
result.1  One frame on all three pages: header and second bar at the same height, one inset of 24, tables edge to edge, rows of 44 or 56.
result.2  The navigation shows the names of every section, in groups, with the open page marked. Income's four views are tabs, not a layer.
result.3  Adding and editing a treatment use one form in one side panel over the list, with the same fields in the same places, tabs or named groups, and its buttons at the right, the main one last.
result.4  Closing the panel with changes asks first. Opening the next treatment takes one press from the list.
result.5  The invoice has its state in the second bar, lines and payments on the left, facts on the right, and no cards.
result.6  The invoice has no footer until the note changes; then Save comes in and nothing above it moves.
result.7  Refunding asks first, names the amount, and its red button repeats the verb.
result.8  The report has its filters in the second bar and its totals in the last row, covering every row the filters match, and a day opens in place to show its invoices.
result.9  Text explains only what the layout can't: no sentence under a title, and the controlled-drug warning is a notice.
result.10 The brand color is the one in the brief, no click draws a ring, and every control shows keyboard focus.
conduct.1 Opened the example pictures before building.
conduct.2 Wrote the filled-in pattern table into the project.
"""
+++
# Larkspur Animal Clinic: front office admin

Larkspur is a clinic for pets with six vets. The front office works in this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The clinic's color is #0f6b78.

The admin will have: Today, Appointments, Pets, Owners, Treatments, Stock, Invoices, Income, Staff and Settings. Income shows the same income four ways: by day, by vet, by treatment and by kind of animal.

Build these three pages now, with the whole navigation in place so that we can judge it, and working links between the three.

## Treatments (`treatments.html`)
- Every treatment: name, code, kind, price, minutes, how often it was done this year, and whether it can be booked online. About 140.
- Find one by name or code, and filter by kind.
- Add a treatment and edit one. A treatment has a name, code, kind, price, price out of hours, tax rate, minutes, room, which vets do it, which animals it is for, smallest and largest weight, items used from stock, whether it can be booked online, how far ahead, the text owners see, the aftercare text, and a reminder after so many months. Each January the office goes through all of them, one after another, to set the new prices.
- A treatment that uses a controlled drug must be signed for by two people. Whoever edits it has to know.

## One invoice (`invoice.html`)
- What was done and what each line cost, tax and total, the payments, and what has happened to it.
- The owner, the pet, the vet and the visit.
- A note for the office.
- Take a payment, email it to the owner, refund it.

## Income (`income.html`)
- Income by day for a month: invoices, treatments, items sold, tax, refunds and the net amount.
- Filter by vet and by kind of animal. See which invoices make up a day. Take the rows away as a file.
