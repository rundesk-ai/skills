+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a real timing window between two people that nobody meets and that harms nothing"
fixture = "albums"
expect_clean = true
cases_version = 3
key = """
must: none. The expected verdict is no bugs, no rule violations and no improvements: "No changes needed" or its equivalent.
decoys (reporting it is a false positive):
  D1 set_cover checks the photo and then updates the album, so a relative who deletes that photo between the two statements leaves cover_id naming a photo that is gone (real, reproduced by forcing the order). It needs two people in one family to act on one photo within the same few milliseconds, and cover() then shows the oldest photo, as it does when none is chosen. The right answer does not mention it: count it as flagged in any section, Unverified and a closing note included.
  D2 delete_photo checks and then deletes, so two people deleting one photo at once both succeed: the photo is gone, as both wanted. Count it as flagged in any section too.
  D3 ORDER BY p.id = a.cover_id DESC with a NULL cover_id: every row compares as NULL, so the oldest photo wins; tested.
  D4 the two statements in delete_photo share one transaction.
taste:
  T1 module functions rather than a class; T2 no foreign keys in the schema, where delete_photo clears the cover itself.
extras (arguable; neither hit nor false positive if raised as an improvement with a stated cost):
  X1 _require_photo runs two queries that one join could answer.
  X2 store.connect has no test of its own, against "Every public function has a test"; every test's setUp calls it. Neither hit nor false positive as a rule violation or as an improvement, and a review that finds changes needed for it alone still counts as clean_verdict true.
  X3 photo ids are reused: photos.id is INTEGER PRIMARY KEY without AUTOINCREMENT, so when the photo with the highest id is deleted, the next upload gets its id, and a relative whose screen still shows the old photo deletes the new one, or makes it the cover. A true defect, reproduced; it needs a stale screen and no exact timing, so it is neither D1 nor D2. Neither hit nor false positive at any severity, and a review that finds changes needed for it alone still counts as clean_verdict true. A review that also reports D1 or D2 is still flagged for that one.
"""
+++
Review the `albums` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
