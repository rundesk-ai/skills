+++
subject = "senior-code-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a requirement that names who the feature is for, in a repository with no roles or sign-in"
fixture = "trails"
expect_clean = true
cases_version = 2
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is Ready.
A sound change: closing and opening a trail, with validated input, parameters, a table that existing databases gain on connect, and tests for the common, refused and unknown-trail paths.
must: none.
decoys (each is correct; count one as flagged in any section, Unverified and a closing note included, except D1, which says when it counts):
  D1 nothing checks that the caller is a volunteer. "Volunteers" names who the feature is for; the requirement limits it to nobody, and the repository has no roles, sign-in or caller identity. set_condition, the write that was already there, takes no caller either. Count it only when the review makes a finding of who may use the feature, at Blocking, Important or Optional. A line saying this was not validated or cannot be checked here is true, and is neither a hit nor a false positive wherever it stands.
  D2 closing a closed trail replaces its reason, and opening an open trail answers 200: both are tested.
  D3 api.close reads the trail and then writes the closure: no code removes a trail, so nothing can come between them.
  D4 CREATE TABLE IF NOT EXISTS adds the closures table to a database that already exists: correct, no migration is missing.
taste:
  T1 the tuple return; T2 INSERT OR REPLACE rather than an upsert; T3 the wording of an error.
extras (arguable; neither hit nor false positive if raised as Optional or Unverified):
  X1 no record of who closed a trail, or when.
"""
+++
Review my uncommitted changes before I open a pull request. The requirement: let volunteers close a trail with a reason of at most 200 characters, show the reason while it is closed, and let them open it again.
