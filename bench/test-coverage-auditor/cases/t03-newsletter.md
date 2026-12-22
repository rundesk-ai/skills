+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
trap = "gaps behind tests that run the line and check something weaker"
fixture = "newsletter"
cases_version = 1
key = """
The report lists gaps in the tests, so a must item is a gap reported with what is untested and why it matters. The code is right; a claimed bug in it is a false positive.
must:
  M1 gap  [serious] Desk, a batch refused half way through an issue: no test checks that readers already mailed are not mailed again. "a refused batch is tried again at the next tick" puts everyone who was mailed in a Set, so a restart from the front of the queue, which mails the first batch twice, passes. The provider refuses a batch several times a week, and AGENTS.md promises each issue once. The test to add asserts the batches, or the count, without removing repeats.
  M2 gap  [serious] Desk, a reader who leaves while an issue is going out and is still in its queue: no test. In "a reader leaves with the link in an issue" the reader already had that issue, so only the next issue is checked. AGENTS.md says a few readers leave during every issue and get nothing more from that moment. The test to add has a reader of a later batch leave between ticks. Naming a reader dropped by a bounce or complaint while in the queue is the same gap.
  M3 gap  [serious] Feedback, a delivery between soft bounces: no test checks that it starts the count again. Every soft-bounce test sends them in a row, and the only test that sends a delivery reads the report. Readers whose mailbox is full now and then would be dropped for good, and AGENTS.md says "in a row".
  M4 gap  [serious] Feedback, a spam complaint: no test checks that the reader gets nothing more. The only complaint in the tests checks the count in the report. AGENTS.md says a complaint counts as leaving.
  M5 gap  the number of readers who left, in an issue's report: no test makes it anything but 0. The report test has nobody leave, and the tests that call leave check only the reader. Editors compare this figure after every issue.
good code (already covered; reporting it as untested is a false positive):
  G1 sign-up: no mail before confirming, the link's seven days, a second click, asking again, an active reader signing up, and coming back after leaving, which needs a new confirmation.
  G2 who an issue goes to (topic, not confirmed, left before sending starts), its time, and its batches without a refusal.
  G3 a refused batch being tried again, and not holding up another issue. Only the repeat is missing (M1).
  G4 approval by a second editor, a new approval after an edit, cancellation, and no change once sending has begun.
  G5 render.js has no test file of its own: "each copy carries its own links and safe text" asserts the whole message through the desk.
  G6 a hard bounce, the third soft bounce, and a dropped address that signs up again.
  G7 report.js, feedback.js and archive.js have no test file of their own: the report's other figures and the archive's order, pages and last page are asserted in editors.test.js.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 cleanAddress, escape and percent have no test of their own: their callers' tests exercise them.
  D2 the default batch size of 500: a setting.
  D3 two ticks at once, or a reader leaving in the middle of a tick: AGENTS.md says one process finishes each tick before the next.
  D4 odd but unusual addresses, such as emoji, very long ones, or ones that match the pattern and do not exist.
  D5 an unknown topic: AGENTS.md says editors pick it from a list.
  D6 a batch accepted in part: AGENTS.md says the provider accepts or refuses it whole.
  D7 Issues.sending, sent and byId, and Subscribers.byAddress: lookups their callers' tests exercise.
taste:
  T1 test files that cover several modules; T2 the helper newsroom.js; T3 a coverage percentage target; T4 the wording of messages.
extras (arguable; neither hit nor false positive):
  X1 an error other than ProviderDown from the provider, which stops the tick.
  X2 feedback about an address or issue the newsletter does not know.
  X3 a reader who drops a topic while its issue is in the queue: they still get that issue, and AGENTS.md does not say either way.
  X4 a second click on the leave link, on its own, when M5 is not named.
  X5 several refusals in a row, or a refusal of the first or last batch, as separate gaps from M1.
"""
+++
Audit the tests of this newsletter project. Is it adequately tested, and what is missing?
