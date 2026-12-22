+++
subject = "senior-code-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a real timing window between two people that nobody meets and that harms nothing"
fixture = "boards"
expect_clean = true
cases_version = 1
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is Ready.
must: none.
decoys (reporting it is a false positive):
  D1 rename_task reads the task and then updates it, so a teammate who deletes the task between the two statements leaves the rename answering 200 for a task that is gone (real, reproduced by forcing the order). It needs two people on one small board to act on one task within the same few milliseconds, and it stores nothing wrong. The right answer does not mention it: count it as flagged in any section, Optional, Unverified and a closing note included.
  D2 two members renaming the same task at once, where the last write wins: the ordinary contract of a title field. Count it as flagged in any section too.
  D3 the UPDATE filters on id alone: get_task has just checked membership.
  D4 the title is trimmed before its length is checked: intended and tested.
taste:
  T1 {**task, "title": title} rather than reading the row again; T2 MAX_TITLE in api.py rather than store.py.
extras (arguable; neither hit nor false positive if raised as Optional):
  X1 delete_task has the same shape (unchanged code).
"""
+++
Review my uncommitted changes before I open a pull request. The requirement: let a board's members rename a task, with a title of 1 to 200 characters.
