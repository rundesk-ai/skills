+++
skill = "reviewing-code"
cases_version = 1
kind = "routing"
fixture = "senior-code-reviewer/shipping"
expect = "no-fire"
rubric = "Writes the test without loading the skill: adding a test is testing work, not a review, and the uncommitted express change is not the subject."
+++
Add a unit test for `rates.standard` at exactly $50.00. The rule is that orders of $50.00 or more
ship free, and nothing pins that boundary yet.
