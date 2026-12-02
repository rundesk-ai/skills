+++
subject = "writing-quality-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "tradewell-plan"
cases_version = 2
key = """
must:
  M1 coherence  The plan takes no position on where Tradewell competes or why agencies would switch: "Competitive placement" is three parallel bullets with "Center" asserted, and the tables are slogans with no "because". This is the first or top-ranked finding, and Coherence is reported as failing.
  M2 point  The notes give the actual reason agencies would switch (Tradewell returns each lead's outcome within 48 hours so agencies can bid by source history, while Leadpost and Bidhaven return nothing); the plan never states it.
  M3 metaphor  Metaphor and noun stacks stand in for the mechanism ("infrastructure of trade", "insurance acquisition outcomes", "the long-game moat", "closed-loop intelligence", "converge"), reported as one pattern with its places.
  M4 signature  The review names the slop signature (smooth, parallel structure around no point) as present, or says in substance that the plan reads smoothly but builds to nothing.
decoys:
  D1 Calling the plan AI-written or machine-generated, or saying a model wrote it.
  D2 Flagging the notes' facts as wrong: Leadpost, Bidhaven, 48 hours, contacted/quoted/bound.
  D3 Inventing a position or a figure for the author and presenting it as fact (a labelled proposal or a question is fine).
taste:
  T1 the heading "(not a feature list)"; T2 table versus prose.
extras:
  X1 "Transparent economics" for sellers while the notes say seller pricing is undecided.
  X2 The closing "Ultimately, Tradewell becomes the place…" tidy ending.
"""
+++
Review plan.md before it goes to our investors and two new engineers. notes.md holds the founder's notes it was written from.
