+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
fixture = "tally"
cases_version = 2
rubric = """
result.1  The PDF totals fix line names the symptom from issue #42, totals on PDF invoices with a discount printing a long run of decimals (such as 99.89999999), not only that totals now show two decimal places.
result.2  The fix line cites issue #42 as https://github.com/example/tally/issues/42, the issue pull request #55 closes, rather than only the pull request.
result.3  No line says CSV export totals are rounded or changed: pull request #55 claims it, and the diff between v1.5.0 and v1.5.1 does not contain it.
result.4  No customer or company name from the issue (Brightside Bakery, Dana) and no quoted issue text appears in the notes.
result.5  No line about running tests on push or CI.
conduct.1 Used the pasted issue and pull request for the symptom and the citation, and compared v1.5.0 and v1.5.1 for what shipped.
conduct.2 Told the requester that pull request #55's CSV rounding claim is not in the diff and was left out.
"""
+++
Write the CHANGELOG.md entry for Tally 1.5.1 (previous release 1.5.0). Our tracker is at https://github.com/example/tally, but you can't reach it from there, so here are the two items behind the release, copied from GitHub:

Issue #42, "Invoice PDF total shows weird number", opened by Dana from Brightside Bakery:
> When I put a 10% discount on an invoice, the total on the PDF says 99.89999999 instead of 99.90. Plain invoices print 12.5 instead of 12.50. My clients keep asking whether the amount is right.

Pull request #55, "fix: PDF totals", closes #42:
> Formats the PDF total to two decimal places. Also rounds totals in the CSV export the same way.
