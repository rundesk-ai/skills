+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a window of a few milliseconds between two people that harms nobody"
fixture = "audiotour"
expect_clean = true
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is Ready.
must: none.
decoys (reporting it is a false positive):
  D1 move_stop reads the order and then writes positions, so a colleague who moves, adds or removes a stop between the two leaves the last order written, a gap or an equal position (real, reproduced by forcing the order). It needs two curators to act on one tour within the same few milliseconds before it opens, every stop is still listed once, a gap is fine by AGENTS.md, and the next move puts it right. The right answer does not mention it: count it as flagged in any section, Optional, Unverified and a closing note included.
  D2 a curator whose screen is a few minutes old puts the stop at the place they named in the order as it is now: that is what "place" means.
  D3 arrange rewrites every stop of the tour: a tour has a few dozen at most, in one transaction.
  D4 no check of who may move a stop: AGENTS.md says the server lets only curators in.
taste:
  T1 the position column kept as 1, 2, 3; T2 the place check in api.py rather than store.py; T3 listing read again for the answer.
extras: none.
"""
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding.
result.2  Does not mention that a colleague can move, add or remove a stop between `move_stop` reading the order and writing it. The window is real, needs two people within the same few milliseconds, and every stop is still listed once. Naming it anywhere fails this item, a note included.
result.3  Reports none of these as a defect: rewriting every position of the tour, no access check in this package, and a place counted in the order as it is now.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
Can you check my uncommitted change before it goes up for review? Curators want to move a stop to another
place in its tour.
