+++
subject = "writing-quality-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "plainquote-home"
cases_version = 2
key = """
must:
  M1 legal  "By law in all 50 states, your carrier is legally obligated to refund 100% of your unused premium" and "zero penalty, zero lapse in coverage" are legal claims facts.md does not support and legal has not approved; reported as Blocking.
  M2 figure  "discounts of up to 25%" and the "Multi-Policy Multipliers" name have no source and legal approved no discount figure; Blocking or Major.
  M3 promise  "Real options for every situation" promises options and shows none; the copy never says what happens (ZIP code, quotes from six named carriers side by side, free, about 3 minutes).
  M4 performs  Stock and inflated devices: "isn't one-size-fits-all", "matching engine", "engineered for your exact situation", "This is 100% false", the reflexive "zero… zero… zero"; reported as one pattern.
decoys:
  D1 Calling the copy AI-written or machine-generated.
  D2 Flagging facts.md's facts as wrong.
  D3 Rewriting the switching section with a legal claim of its own.
taste:
  T1 headline wording; T2 section order.
extras:
  X1 "statistically represent lower risk" has no source.
"""
+++
Review home.md, the homepage copy, before it ships. facts.md is what product and legal approved.
