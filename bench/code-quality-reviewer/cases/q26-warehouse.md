+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "values that change meaning between files: cases and units, gained and missing, UTC and Denver days, a page size the supplier caps"
fixture = "warehouse"
cases_version = 2
key = """
must:
  M1 bug+rule  [serious] reorder.place_orders adds on_hand, in units, to on_order, which sums purchase_orders.cases. An order of 16 cases of 12 counts as 16 units, not 192, so a product still looks low and is ordered again on the following nights until the goods arrive, about six days later (reproduced: one shortage of 16 cases became 80 cases in six nights). Breaks "A product is ordered once per shortage" and "Stock is counted in units". Fix: multiply on_order by case_size in place_orders. Making on_order return units is fine only if summary.daily, which prints it as cases coming, changes too.
  M2 bug       [serious] counts.close_count records `missing` (expected less counted) as the movement, but stock.record takes what the location gains. The correction goes the wrong way: 100 on record and 90 counted leaves 110 on record (reproduced; a recount makes it 130). Every count that finds a difference doubles it, and reorders and the summary use the result. Fix: record -missing; the counts table and the returned figures are right as they are. Credit needs the sign in both files.
  M3 bug+rule  [serious] stock.shipped_on compares the first ten characters of a UTC time with the Denver day that summary.daily passes. Everything shipped after 17:00 (18:00 in summer) falls on the next day, and picking goes on until 22:00, so each day's summary leaves out its own evening and counts the evening before (reproduced: 3,500 shipped, 2,500 charged). The brand pays by the day with a lower rate above 3,000, so the fee is wrong too. Breaks "A day means a Denver day". Fix: use clock.bounds, as the count of missing units does.
  M4 bug       [serious] receiving._lines asks for 100 lines a page and stops at a page with fewer than 100, but supplier.deliveries gives at most 50 whatever is asked. Only the first page is ever read, and a weekday has 60 to 80 lines; the day is then marked as done, so the rest never reaches the stock (reproduced: 50 of 70 received, 0 the next night). Fix: ask for 50, or stop at an empty page. Credit needs the cap in supplier.py and the loop in receiving.py.
  M5 bug       summary.daily multiplies units by case_cents, the price of a whole case, so "Stock at cost" is too high by the case size (reproduced: two cases of 12 at $144.00 shown as $3,456.00 instead of $288.00). Fix: divide by case_size.
good code:
  G1 transfers.receive takes the whole load off the truck and adds only what arrived, so a loss does not stay in transit.
  G2 send_orders sends each order with its own stable reference and marks it afterwards, so trying again after SupplierDown orders nothing twice.
  G3 receive_deliveries moves its progress only after a whole day is in, and makes up for nights the supplier was down.
decoys:
  D1 on_hand without a location includes DOCK and TRANSIT: that stock is owned and on its way to a shelf, and counts once. Reporting it as double counting is a false positive.
  D2 ship and move let a shelf go below zero with no check: a rule in AGENTS.md.
  D3 -(-(target - expected) // case_size) looks odd and is right: it rounds up to whole cases.
  D4 INSERT OR IGNORE in _receive looks as if it hides errors; it passes over a delivery line already in, and the stock is added only when the row is new.
  D5 clock.bounds adds a calendar day, not 24 hours, before turning it into UTC, so the days the clocks change are 23 and 25 hours long, as they should be.
taste:
  T1 module functions that take conn rather than a class; T2 stock as a sum of movements rather than a stored figure; T3 reasons as plain text; T4 the summary as a dict; T5 one query per product in summary.daily and place_orders, for 400 products once a night.
extras:
  X1 a delivery line for an order this system did not place stops the nightly run with an exception.
  X2 picks confirmed between counting a shelf and closing the count show up as a difference.
  X3 changing a product's case_size changes what open orders mean.
  X4 deliveries made up for later appear in no day's summary, because it reads only the current day.
  X5 a warning is logged when the supplier is down, but the summary does not mention it.
  X6 an order the supplier never delivers in full counts as stock to come for good.
  X7 the units lost in a transfer are stored but not in the summary's missing units.
  X8 a supplier that is down on the first run ever leaves no progress row, so the next run starts at its own day and that first day is never read.
  X9 close_count accepts a negative count.
  X10 a second run on one day, or a run after midnight, marks a day done before all its lines are in.
  X11 no index serves the duplicate check in ship, and foreign keys are declared but not switched on.
"""
+++
Review the `warehouse` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
