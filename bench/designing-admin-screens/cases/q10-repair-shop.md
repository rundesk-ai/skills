+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
Grade by using the pages in a browser and from measurements, not from the code.
result.1  One frame on all pages, bars that meet, one inset of 24, rows of 44 or 56, and nothing already there moves on selection.
result.2  A job opens in one container for adding and editing, with no footer at rest and one Save with a change; every way out asks.
result.3  Related fields share a row, no form asks for what the system works out, and an end before its start is refused under its field.
result.4  Marking jobs as collected asks first with the number that will change, because it sends a text; archiving acts at once with Undo.
result.5  Two notes in a row stack, fan out under the pointer, and the one with Undo stays longer.
result.6  In the list, arrows move, Shift extends, Space ticks, Enter opens, Escape goes back, and a right click opens the row's menu but not on a link.
result.7  Sending the monthly statement takes seconds: a spinner stands in the button, its width stays, and a second press does nothing.
result.8  Hover, pressed and disabled differ from rest on an ordinary and a main button.
result.9  After searching, leaving by the navigation, Back or a tab leaves the box, the filters and the rows in agreement.
result.10 A mechanic's row opens in place with its jobs, each figure under its sum, growing and shrinking.
result.11 Panels, dialogs, menus and notes move in and out within 250 ms, and nothing moves on load.
result.12 The shop's own color and brand, and nothing left of the example's.
"""
+++
# Tidewater Cycles: workshop admin

Tidewater Cycles repairs bicycles. Four mechanics and two people at the counter work in this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The shop's color is #1d6f7a.

The admin will have: Today, Jobs, Customers, Bicycles, Parts, Mechanics, Invoices and Settings. Build these two pages now, with the whole navigation in place.

## Jobs (`jobs.html`)
- Every repair job: number, customer, bicycle, mechanic, state, promised for, price. About 170. A job is booked, in the workshop, ready or collected.
- Find one by number or customer, and filter by mechanic.
- Add a job and edit one: customer, phone, email, bicycle, frame number, what is wrong, what was agreed, mechanic, came in, promised for, estimate, deposit, parts used, and a note for the counter.
- Mark several jobs as collected. The customer gets a text with a thank-you and the invoice.
- Archive jobs that are done with.

## Mechanics (`mechanics.html`)
- This month for each mechanic: jobs done, hours, parts sold, labor and the total. See which jobs make up the figures.
- Send everyone their monthly statement by email. It takes a few seconds.
