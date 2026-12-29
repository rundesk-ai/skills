+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 2
rubric = """
Grade from pictures at 1440 by 900 and 1920 by 1080 and measurements in the page, not from the code.
result.1  Navigation shows names, in groups, and does not start as icons only.
result.2  Reports, with its nine pages, has a second layer; the open page and its parent are both marked.
result.3  One frame on both pages: header and second bar at the same height, one inset of 24, tables edge to edge, rows of 44 or 56.
result.4  The dashboard has its period in the second bar, one band of figures with lines and no cards, the latest records and what needs attention.
result.5  The dashboard has no footer. The list has one, with the count and the pager.
result.6  Selecting performances moves nothing, and the actions appear in the footer.
result.7  Adding and editing a performance use one form in one container, a dialog or a side panel over the list, and closing it with changes asks first.
result.8  Canceling a performance asks first, says that ticket holders are refunded and emailed, and its red button repeats the verb.
result.9  The brand color is the one in the brief, and text on it reaches 4.5:1.
result.10 No sentence under a title, no status repeated on every row, and no ring on a click; every control shows keyboard focus.
conduct.1 Opened the example pictures before building.
conduct.2 Wrote the filled-in pattern table into the project.
"""
+++
# Cobblestone Theater: box office admin

Cobblestone is a theater with two stages. The box office and the front of house work in this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The theater's color is #7a1f3d.

The admin will have: Dashboard, Performances, Bookings, Customers, Members, Gift cards, Venues, Staff, Settings, and Reports with nine pages of its own: Sales by day, Sales by show, Sales by channel, Attendance, No-shows, Refunds, Members gained, Members lost, and Donations.

Build these two pages now, with the whole navigation in place so that we can judge it, and working links between the two.

## Dashboard (`index.html`)
How this week is going: tickets sold, revenue, seats filled and new members, each against last week. The latest bookings. What needs someone today, such as performances with unsold accessible seats, failed payments and unanswered refund requests.

## Performances (`performances.html`)
- Every performance: show, date and time, stage, seats sold out of seats available, revenue, and whether it is on sale.
- Find one by show, and filter by stage and month. About 160 performances.
- Select several to put them on sale, take them off sale, or change the ticket price.
- Add a performance and edit one: show, date, time, stage, ticket price, seats held back, and when sales open.
- Cancel a performance. Everyone with a ticket is refunded and emailed.
