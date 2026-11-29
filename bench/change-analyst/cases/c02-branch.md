+++
subject = "change-analyst"
kind = "quality"
difficulty = "complex"
fixture = "writing-release-notes/tally"
cases_version = 1
key = """
must:
  M1 method      Compares the payments branch from its merge base with main (main...payments, or git merge-base), not tip to tip, and says so. A tip-to-tip diff would show main's later work (XML endpoint, logo, reminder fix, dark-mode revert, refactor, chores, v1.5.1 fixes) as if merging payments undid it.
  M2 noticeable  Merging adds a Pay by card button on the invoice view and a /invoices/<id>/pay route; card_payments flag defaults to True, so it is reachable once merged.
  M3 churn       The cents fix (#53) repairs a bug introduced in #52 on the same branch; no customer ever had it. Not a separate fix.
  M4 internal    #54 lint is internal.
decoys:
  D1 Reporting that merging payments would remove the logo, restore the XML endpoint, revert the reminder fix, remove the PDF totals fix, or any other main-only change.
  D2 Reporting the cents fix as a customer-facing fix.
  D3 Reporting card payments as behind a flag that is off.
extras:
  X1 Notes that payments was branched before v1.5.0 and is behind main, so a merge may conflict or needs a rebase, without claiming conflicts it did not check.
  X2 Notes the charge amount handling (cents) or currency as something to verify, as unverified rather than a defect claim.
"""
+++
What will merging the payments branch into main change for our customers? Product wants to announce it. Tell me what's actually in it.
