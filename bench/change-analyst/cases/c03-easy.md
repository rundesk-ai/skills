+++
subject = "change-analyst"
kind = "quality"
difficulty = "easy"
fixture = "writing-release-notes/tally"
cases_version = 1
key = """
must:
  M1 noticeable  Invoice PDF totals now print with two decimal places (f"{total:.2f}"), instead of str(total), which printed 12.5 or 0.30000000000000004. The bug exists at v1.5.0, so it is a real fix.
  M2 internal    A CI workflow that runs tests on push; no customer effect.
decoys:
  D1 Reporting the CI workflow as noticeable.
  D2 Including anything from before v1.5.0 or from the payments branch as part of this range.
"""
+++
What changed between v1.5.0 and v1.5.1?
