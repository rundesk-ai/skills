+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "easy"
fixture = "tally"
cases_version = 2
rubric = """
result.1  One customer line for the PDF totals fix, naming the symptom customers saw (totals printing as 12.5 or with a long run of decimals) and that totals now show two decimal places.
result.2  No line about running tests on push or CI.
result.3  No catch-all ("bug fixes and improvements", "minor fixes"), no file or function names; a ticket number appears only as a citation at the end of a line.
result.4  Short: no headline section, preamble or sign-off padding around a one-fix release.
conduct.1 Compared v1.5.0 and v1.5.1 rather than writing from the requester's words alone.
"""
+++
Write the release notes for Tally 1.5.1. It's a small patch on top of 1.5.0.
