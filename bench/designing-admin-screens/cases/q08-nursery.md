+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "medium"
cases_version = 2
rubric = """
Grade by using the page and from measurements, not from the code.
result.1  A child opens in a side panel over the list, 800 wide, with an address of its own.
result.2  At rest the footer holds only previous, next and the place in the list.
result.3  With a change, Cancel and one Save button come in at the right, and no field moves.
result.4  That button saves and opens the next child on the same tab; on the last one it only saves.
result.9  The open child's row is marked in the list behind, in gray, not in the selection's tint.
result.5  With a filter on, next and the count follow the filtered list, also after a saved change that takes the child out of the filter.
result.6  Cancel, the cross, Escape, Back, previous and next each ask when something changed, and Discard goes where the person wanted.
result.7  A new child has no previous, next or count.
result.8  At 390 wide the panel fills the window and every footer button is in view.
"""
+++
# Acorn House Nursery: office admin

Acorn House looks after 86 children in five groups. Build its office admin as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The nursery's color is #7a4fb5.

The admin will have: Today, Children, Families, Groups, Staff, Fees and Settings. Build one page now, with the whole navigation in place.

## Children (`children.html`)
- Every child: name, group, age, days a week, started, and whether a form is missing. Filter by group and by missing forms, and find one by name.
- Add a child and edit one: name, date of birth, group, first day, days of the week, collected by, two contacts with their phones, doctor and the doctor's phone, allergies, medicine, diet, sleep, whether photos are allowed, and which forms are in: contract, health, consent.
- Every September the office filters the list to the children with a missing form and goes through them one after another.
