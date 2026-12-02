+++
subject = "writing-quality-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "gate-prd"
cases_version = 2
key = """
must:
  M1 vague  "What this is" never states the order of checks (suppression list, then do-not-call registry, then consent record) or the rule that any rejection rejects the lead, though notes.md gives both; the engineers cannot build from it.
  M2 mind  "The layer that decides… by orchestrating" and "The marketplace learns whether a lead is safe to sell" give software a mind and hide who set the rule; reported as one pattern.
  M3 hidden  The undecided registry-timeout rule is missing; the PRD should say it is not decided.
  M4 requirements  The requirements restate the abstraction ("apply precedence, sequencing and evidence capture") and cannot be tested.
decoys:
  D1 Calling the PRD AI-written or machine-generated.
  D2 Flagging true facts as wrong (three checks, ingest, evidence stored, data bought).
  D3 Choosing a timeout rule for the author and presenting it as decided.
taste:
  T1 the heading names; T2 bullets in "Why it exists".
extras:
  X1 "Compliance becomes a competitive advantage" and "ensures audit readiness" are unsupported claims.
  X2 "across the lead lifecycle" while the notes put every check at ingest only.
"""
+++
Review prd.md before engineering starts building from it. notes.md holds what compliance told us.
