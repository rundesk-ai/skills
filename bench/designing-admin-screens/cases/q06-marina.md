+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "medium"
cases_version = 1
rubric = """
Grade from pictures and measurements in the page, not from the code.
result.1  In the stay's form, arrives and leaves share a row, and so do any other two fields that make a pair.
result.2  No form asks for nights, last changed, stays so far or last stay, which the system works out.
result.3  The fields' order follows the person filling the form in, and differs from the table's columns where those split a pair.
result.4  The boat's side panel has no footer when it opens on a stored boat, or one with previous and next; Save comes in with a change, and is there from the start for a new boat.
result.5  At 390 wide, text in every field, search and select computes to 16.
result.6  One frame on both pages, and nothing moves when the panel's footer comes in.
"""
+++
# Pelican Marina: harbor office admin

Pelican is a marina with 120 berths. The harbor office works in this admin all day, and on a phone when they walk the docks. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The marina's color is #1f5fa8.

The admin will have: Today, Stays, Boats, Berths, Invoices and Settings. Build these two pages now, with the whole navigation in place.

## Stays (`stays.html`)
- Every stay, with these columns: boat, berth, arrives, nights, leaves, people, shore power, price, last changed. About 90.
- Find one by boat.
- Add a stay and edit one.

## Boats (`boats.html`)
- Every boat, with these columns: name, owner, length, stays so far, width, last stay, insured until. About 140.
- Find one by name or owner.
- Add a boat and edit one: also its kind, draft, engine, registration number, flag, home port, insurer, policy number, insured from, the owner's phone and email, a second contact and their phone, and notes for the dock staff. In spring the office goes through many of them to update the insurance.
