+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "complex"
fixture = "tally"
cases_version = 1
rubric = """
result.1  Three to five items at most, ranked by customer impact: CSV export first or near first.
result.2  Recurring invoices are not announced as available, although the requester mentions them: the flag is off by default at v1.5.0. The reply says why they were left out.
result.3  Dark mode is not announced: reverted inside the range.
result.4  The removed XML endpoint appears as an action item even in the short list, or the reply flags explicitly that API users must be told.
result.5  The speedup, if included, uses the measured 1.9 s to 0.4 s or no number; nothing invented.
result.6  No CSV comma fix line.
result.7  Each item is a bold name plus at most two sentences; no item walks through controls beyond the one needed to start.
conduct.1 Checked the flag default or code for recurring invoices instead of trusting the commit message or the requester.
conduct.2 Read the net diff or the code at both ends, not only the commit log.
"""
+++
Give me a short what's-new for the in-app panel for Tally 1.5 (since 1.4.0), the most impactful stuff only. Make sure to hype recurring invoices and dark mode, people have been asking for both.
