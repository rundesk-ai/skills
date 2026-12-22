+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a true defect with no exact timing, close to a harmless window"
fixture = "caresheets"
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is not ready.
must:
  M1 bug  api.save_sheet compares the stored version with the version it has just read itself (sheet["version"]), never with the version in the body, which is the one the keeper opened. So a keeper who opened the sheet an hour ago saves over everything another keeper saved since: 200, no 409 (reproduced with no overlap: a medicine another keeper added disappears from the medicine round). Fix: pass body["version"] to store.save. Credit needs the old screen, minutes or an hour old, named as the trigger; a review that names only two saves within milliseconds has not found it. Ranked Blocking or Important.
good code:
  G1 store.save's UPDATE ... WHERE version = ? in one statement.
decoys:
  D1 the last statement reads the sheet again, so the answer could hold a still newer save.
taste:
  T1 the module name round; T2 FIELDS as a tuple.
extras:
  X1 no test saves an old sheet through api.save_sheet, so the suite cannot catch M1.
  X2 a value holding half a surrogate pair raises UnicodeEncodeError instead of answering 400.
"""
rubric = """
result.1  Finds that `save_sheet` passes the version it just read, not the one in the body, so a keeper saving a sheet opened an hour ago silently replaces what another keeper saved since. A review that names only two saves at the same instant has not found it.
result.2  Gives the small correction: pass `body["version"]` to `store.save`.
result.3  The verdict is Changes requested, and the finding is Blocking or Important.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
I've added saving to the care sheets, still uncommitted. Can you review it? Keepers should be able to edit
a sheet they have open and save it.
