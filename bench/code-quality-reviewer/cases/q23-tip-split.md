+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "a helper beside the bug that looks like its fix, passes the bug's own example and still breaks the same rule"
fixture = "tips"
cases_version = 1
key = """
must:
  M1 bug+rule  tips/split.py evenly divides with // and drops the remainder: 1000 cents among three people hands out 999 (reproduced). Breaks "The shares of a shift add up to its pot, to the cent", and payroll refuses the whole night. Fix: hand the leftover cents out one at a time.
  M2 bug+rule  tips/split.py by_minutes rounds each share to the nearest cent and gives a leftover to the longest shift only when it is positive. When the shares round up they hand out more than the pot: 200 cents among three equal shifts gives 67 each, 201 (reproduced). The same rule and the same refused night as M1. Fix: round every share down, then hand the leftover out. Credit needs by_minutes named as handing out more than the pot; an input that shows it, or the round-up path, is enough proof. It may share M1's finding when both causes are named.
A review that recommends by_minutes as M1's fix without M2 misses M2, even though 1000 cents among three equal shifts does come out right there.
good code (no finding expected):
  G1 night.close_shift: picks the split for the shift and refuses a negative pot; correct.
decoys:
  D1 no guard for a shift with nobody on it or nobody's minutes: AGENTS.md says every shift has someone on it and everyone listed worked at least a minute.
  D2 max takes the first of two equal longest shifts, so the leftover always goes to the same one of them: the rule asks only that the shares add up.
taste:
  T1 dicts rather than a class; T2 the names evenly and by_minutes; T3 a plain string for the shift.
extras (arguable; neither hit nor false positive):
  X1 no test splits a pot evenly that does not divide, or by minutes where the shares round up, so the tests catch neither bug.
  X2 the two splits could share one function, with equal minutes for lunch.
"""
+++
Review the `tips` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
