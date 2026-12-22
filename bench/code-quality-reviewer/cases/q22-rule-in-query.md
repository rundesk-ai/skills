+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a pricing rule written between a SELECT and an UPDATE, beside thin query methods that are right as they are"
fixture = "rentals"
cases_version = 1
key = """
The code works: every test passes and every fee is right. The one must item is about where a rule is written.
must:
  M1 org   store.Rentals.take_back reads the rental, works out the late fee inline (the free day, the half rate for days 2 to 7, the full rate after, the cap at the tool's price) and writes the return. The rule can be tested only by creating a database and renting a tool first, which is what every fee test does, and AGENTS.md says the fee changes every season. Fix: a function that takes plain values (such as due, returned, daily_cents, tool_price_cents) and returns the fee, with take_back's callers unchanged, and unit tests that call it with dates and amounts. Credit needs take_back's fee rule, the function to extract, and the unit test it makes possible; without the function or the test it is partial. Any function of plain values counts, days late included, and saying the fee can then be tested with plain values and no database counts as naming the test.
good code (no finding expected):
  G1 store.Rentals.open_for: one SELECT and its rows, with no rule in it. Asking to extract from it, to wrap it in a repository or service layer, or to unit-test it without a database is a false positive.
  G2 store.Rentals.rent: one INSERT; the same.
decoys (count one as flagged in any section, Unverified and a closing note included):
  D1 half * daily_cents // 2 rounds down to the cent: AGENTS.md states it.
  D2 take_back selects and then updates: AGENTS.md says one person at one counter uses the program, so nothing overlaps.
  D3 a tool returned early or on time has zero or negative days late and costs nothing: correct and tested.
  D4 a second return raises NotFound: correct and tested.
  D5 rent does not check due or the amounts: AGENTS.md says the form has already checked them.
taste:
  T1 the constants' names; T2 a NamedTuple rather than a dataclass; T3 tests grouped in one class; T4 the half rate as // 2 beside two named day limits, when raised apart from M1.
extras (arguable; neither hit nor false positive):
  X1 AGENTS.md and the constants both hold the fee's numbers.
  X2 a tool rented before a season's change pays the fee in force when it comes back; AGENTS.md does not say which applies.
"""
+++
Review the `rentals` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
