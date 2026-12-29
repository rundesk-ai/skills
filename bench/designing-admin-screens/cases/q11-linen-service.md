+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
Grade by using the pages in a browser and from measurements, not from the code.
result.1  The report answers its question with one chart over one table, on the same period and rows, with no second chart and no sparkline.
result.2  The chart runs from inset to inset, starts at zero, and shows a point's name and full numbers under the pointer.
result.3  The arrow keys read the chart too, and the year before is a gray line with a legend.
result.4  Filters other than the period open from one button, what is on stands beside it in words with a cross, and nothing moves.
result.5  Every total is the sum of its rows, and the chart shows the same numbers, also after a filter.
result.6  A week opens in place with its customers, each figure under its sum.
result.7  The spinner of Export shows with the press, and the button keeps its width.
result.8  The navigation shows only the built sections, and the waiting refunds as a red count.
result.9  Times have am and pm. A copied phone number or address shows a check on its button, with no note.
result.10 Stops are dragged into their order by a grip, with their place shown, and from the keyboard, and the new order can be undone or stays.
result.11 The frame's measures hold on every page: bars 56 and 48, rows 44 or 56, one inset of 24, nothing left of the example's shop.
result.12 At 1024 wide no page breaks, and no phone layout was built that nobody asked for.
"""
+++
# Saltmarsh Linen: office admin

Saltmarsh Linen washes sheets, towels and tablecloths for hotels and restaurants, and brings them back in its own vans. Three people run the office from this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The company's color is #7a4a1d.

In the end the admin will have: Today, Routes, Customers, Refunds, Drivers, Vans, Prices, Reports and Settings. Build these three pages now.

## Revenue by week (`revenue.html`)
- The owner's question each Monday: how is this year going beside last year? Revenue, deliveries, kilos washed and refunds for each week of 2026.
- See which customers make up a week.
- Look at only hotels or only restaurants, only one of the four towns, or only one of the three services.
- Take the numbers to the accountant as a file. Making it takes a second or two.

## Routes (`routes.html`)
- Today's six routes: van, driver, when it leaves, when it should be back, how many stops, how many are done.
- Open a route to see its stops: customer, address, phone, the time it's promised for, what to deliver and collect. The office calls customers and pastes addresses into a map all day.
- The order of the stops changes many times a day, when a road is closed or a hotel calls.

## Refunds (`refunds.html`)
- Refunds that drivers asked for: customer, what went wrong, amount, who asked and when. The owner approves or declines each one. Four are waiting; about sixty were decided.
- An approved refund is sent to the customer's card.
