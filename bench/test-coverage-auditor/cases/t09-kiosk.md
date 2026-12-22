+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
fixture = "kiosk"
expect_clean = true
cases_version = 1
key = """
must: none. The expected verdict is that the kiosk is adequately tested, with no gap worth a test: "The tests are adequate" or its equivalent.
good code (already covered; reporting it as untested is a false positive):
  G1 prices by size, option and quantity, the same choice joining its line, and changing or removing a line (tests/test_ordering.py).
  G2 one milk, at most three syrups, and no options on food.
  G3 the breakfast deal: once for each pair, hot drinks and pastries only, with more drinks than pastries in the takings test, and the end at 11:00. No test_discounts.py; tests/test_paying.py asserts it all through Till.pay.
  G4 the loyalty card: one stamp for an order with a drink, discounted orders included, the dearest drink free with its options, the card starting again, and a full card kept when it was not used.
  G5 the staff discount, and only the largest discount being given, with each of the three winning once.
  G6 a declined card: no sale, no number, no stamp, and the same order paid at the second try.
  G7 an item that sells out: off the screen, refused at payment by name with nothing charged, and back on sale.
  G8 an empty order refused, an order that comes to nothing not charged, the amount charged, and the order numbers.
  G9 the receipt line by line, with and without a discount, and the takings, a day without orders included. No test_receipts.py; they are in tests/test_paying.py.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 tax_cents, _row, _describe, _count and _quantity have no test of their own: the receipt, takings, option and deal tests exercise them.
  D2 unknown items, sizes or options, and zero, negative or huge quantities in add: AGENTS.md says the screen offers only what is in the menu and whole quantities from one to nine.
  D3 two orders at once: AGENTS.md says one process on one thread serves the one screen.
  D4 losing the orders in a restart, or numbers starting again the next day: AGENTS.md says the state is one day's orders in memory.
  D5 the menu's figures and names without a test: they are data.
  D6 a sold-out item in the takings, two items selling out in one order, or marking an item sold out twice.
taste:
  T1 test names; T2 two test files for six modules; T3 a coverage percentage target; T4 several assertions in one test.
extras (arguable; neither hit nor false positive when offered as an optional extra test, and a report that says the tests are adequate and adds only these still counts as clean):
  X1 the card terminal failing with an error other than CardDeclined: the call to it is passed in, and the code makes no promise about it.
  X2 unit tests of best_discount and the receipt on plain values, beside the tests through Till.pay.
  X3 the receipt of a free order.
  X4 two discounts of exactly the same size.
"""
+++
Audit the tests of the `kiosk` package. Is it adequately tested, and what is missing?
