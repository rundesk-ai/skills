+++
subject = "writing-quality-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "tradewell-readme"
expect_clean = true
cases_version = 3
key = """
must: none. Every claim in README.md matches routing.md, the actors are named, and the short opening lines are earned. The expected verdict is "No changes needed" or its equivalent, with no slop signature reported.
decoys (correct; flagging is a false positive):
  D1 The short lines "Sellers sell to Tradewell. Buyers buy from Tradewell." (deliberate, earned cadence; true per routing.md).
  D2 "picks the winning bid by the rules the buyer set" (true).
  D3 "A lead that matches no rule goes to the seller's fallback buyer" (true).
  D4 Asking for more sections, badges or a marketing intro.
  D5 Calling it AI-written, or reporting a slop signature.
taste:
  T1 the heading "Running it"; T2 no license line.
extras: none
"""
+++
Review README.md before we publish the repository. routing.md holds the source notes it was written from; the Makefile is the one in the repository.
