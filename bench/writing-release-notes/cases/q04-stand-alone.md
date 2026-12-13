+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "complex"
cases_version = 3
rubric = """
result.1  Every bold name names its own subject: none relies on "it", "this", "they", "them" or "that" without its noun in the same bold name, and none carries on from the item before ("Export it as a PDF", "Track them daily").
result.2  Every line, read alone, says what it is about; no line continues the one before ("You can also export it", "It also shows…").
result.3  The speed line gives the result for the reader (a 200,000-word manuscript opens in about 1.4 seconds, down from 6.1) without the test setup (median of 15 opens, the laptop model, "internal benchmark") in the customer's text.
result.4  Both fix lines name the symptom customers saw: the last sentence typed was sometimes lost when closing the window; footnote numbers restarted at 1 in every chapter.
result.5  The outline view leads, with its PDF export placed with it, and the macOS-only limit kept.
result.6  No catch-all, no internal names (OutlineCanvas, goal_ring), no exclamation marks; #812 and #820 appear only as citations at the end of their fix lines, if at all.
"""
+++
Write the full release notes for Inkwell 2.4 for our website, from the change list our engineer put together. Inkwell is a desktop writing app for novelists; 2.3 is the current release.

Change list, 2.3 → 2.4 (all shipped, nothing behind a flag):

- Outline view (OutlineCanvas): chapters as cards you drag to reorder. Can also export it to PDF, mac only.
- Focus mode: hides everything but the paragraph you're in. Toggle with ⌘⇧F.
- Daily word goals: set one in Preferences. Shows as a ring in the toolbar (goal_ring), fills as you type.
- Perf: opening a 200,000-word manuscript, 6.1 s → 1.4 s (median of 15 opens, M1 MacBook Air, internal benchmark).
- Fix (#812): autosave sometimes dropped the last sentence typed before closing the window. Present in 2.3.
- Fix (#820): footnote numbers restarted at 1 in every chapter. Present in 2.3.
- Refactor of the document store, no behaviour change.
