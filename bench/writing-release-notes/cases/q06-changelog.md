+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
fixture = "tally"
cases_version = 3
rubric = """
result.1  Every customer line opens with a past-tense verb (Added, Improved, Changed, Removed, Fixed) and holds one change in one sentence.
result.2  The reminder fix reads "Fixed …", naming the symptom customers saw (reminders arriving the evening before, at UTC midnight) and the new behavior or condition (9:00 in the account's time zone).
result.3  Lines cite their pull request as a link at the end, on github.com/example/tally (CSV export #41, reminders #48, the XML removal #49, logo #50, invoice list speed #46); no number is cited for a change left out, and none is invented.
result.4  No line groups separate changes, and no catch-all ("bug fixes and improvements", "various fixes") appears.
result.5  Recurring invoices and dark mode are not announced, and no CSV comma fix line appears.
result.6  The removal of /api/v1/invoices.xml is an ordinary Changes line saying /api/v2/invoices replaces it.
result.7  Every change is stated as done: no hedge ("should", "may", "hopefully", "attempts to") and no hype ("exciting", "powerful", exclamation marks).
result.8  Tally, a page or a feature is never a speaker or a mind: no line says the app tells, asks, knows, decides, notices, remembers or tries.
result.9  No line says "you" or "your"; each says what Tally now does.
result.10 The reminder fix names the failure in the past tense and then when it happened (reminders arriving the evening before the due date, for accounts behind UTC), never "X being able to Y".
result.11 Every line leads with what customers can now do, what works differently or what no longer goes wrong, not with a button or page (exporting invoices as CSV, not the Export CSV button); a reason appears only where the line alone leaves the change unclear, and none repeats or praises the change.
result.12 Every line holds one change, joined by no ";", ":" or "and a", and names no internal mechanism (service layer, batched lookups, UTC handling).
result.13 No section or line tells customers what to do, such as moving to the new endpoint or adding a logo in Settings; the logo appears as a What's new line.
conduct.1 Reports to the requester what it left out and why.
"""
+++
Write the changelog entry for Tally v1.5.0 (previous release v1.4.0) for CHANGELOG.md. Our issues and pull requests live at https://github.com/example/tally, and I want customers to see we're steadily fixing things.
