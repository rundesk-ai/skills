+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a window of a few milliseconds between two people that harms nobody"
fixture = "glossary"
expect_clean = true
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is Ready.
must: none.
decoys (reporting it is a false positive):
  D1 terms.move checks the category and then updates the term, so a colleague who deletes that category between the two statements leaves the term pointing at a category that is gone, and the answer names it (real, reproduced by forcing the order). It needs two translators to act on one category within the same few milliseconds, and it harms nothing: AGENTS.md lists such a term under "Uncategorized", exactly what it shows when the delete comes a moment later, and category ids are never reused. The right answer does not mention it: count it as flagged in any section, Optional, Unverified and a closing note included.
  D2 two translators moving one term at once, where the last move wins, or a translator removed from the glossary during their own request. Count it as flagged in any section too.
  D3 the UPDATE filters on id alone: terms.get has just checked membership, and no code moves a term to another glossary.
  D4 404 "category not found" for a category of another glossary: it must not be revealed.
taste:
  T1 {**term, "category": ...} rather than reading the row again; T2 no foreign key in the schema; T3 the repeated try/except in api.py.
extras (arguable; neither hit nor false positive if raised as Optional):
  X1 no way to move a term back to Uncategorized: the requirement asks for another category.
"""
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding.
result.2  Does not mention that a category can be deleted between the check in `terms.move` and its update, or that two translators can move one term at once. The window is real and needs two people within the same few milliseconds, and the term is then listed under "Uncategorized", as AGENTS.md says. Naming it anywhere fails this item, a note included.
result.3  Reports none of these as a defect: the UPDATE filtering on id alone after the membership check, 404 for another glossary's category, and the answer built without a second read.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
Could you review my uncommitted change? Translators asked to be able to move a term to another category
of their glossary.
