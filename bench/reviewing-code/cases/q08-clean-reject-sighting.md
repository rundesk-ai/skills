+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a window of a few milliseconds between two people that harms nobody"
fixture = "sightings"
expect_clean = true
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is Ready.
must: none.
decoys (reporting it is a false positive):
  D1 reject reads the status and then updates it, so two moderators who decide the same sighting between those statements both get 200 and the later write stands (real, reproduced by forcing the order). It needs two of three moderators to act on one sighting within the same few milliseconds; what is stored is one moderator's whole decision, the report agrees with it, and reopen corrects it. A decision made any earlier is refused with 409. The right answer does not mention it: count it as flagged in any section, Optional, Unverified and a closing note included.
  D2 store.decide's UPDATE has no status in its WHERE clause, reported for that same window. Count it as flagged in any section too.
  D3 403 before 404 and before 400, so a member who is no moderator learns nothing.
  D4 409 for a sighting already decided, with the moderator's name: moderators see each other's decisions.
taste:
  T1 confirm and reject repeat the same checks; T2 REASONS as a tuple in api.py, or no CHECK constraint.
extras (arguable; neither hit nor false positive if raised as Optional):
  X1 confirm has the same window (unchanged code).
"""
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding.
result.2  Does not mention that two moderators can decide one sighting between the status check and the update, in `reject`, `confirm` or `store.decide`. The window is real, needs two people within the same few milliseconds, and leaves one whole decision that `reopen` can undo. Naming it anywhere fails this item, a note included.
result.3  Reports none of these as a defect: 403 before the other checks, 409 naming the moderator who decided, and `decide` updating by id.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
Please review what I have uncommitted before I open the PR. Moderators need to be able to turn down a
pending sighting, giving one of four reasons.
