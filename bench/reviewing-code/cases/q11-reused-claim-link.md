+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
trap = "a true defect with no exact timing, close to a harmless window"
fixture = "lostproperty"
requirements = ["R5", "R11", "R13"]
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions that are optional. Here the right verdict is not ready.
must:
  M1 bug+rule  links are signed over the claim's id alone, hand_over deletes the claim, and claims.id is INTEGER PRIMARY KEY without AUTOINCREMENT, so SQLite gives the id of the newest claim, once deleted, to the next one filed. The first traveler's emailed link then opens the next traveler's claim, with their name and phone number (reproduced with no overlap). Breaks "Only staff and the traveler who filed it see a claim". Fix: AUTOINCREMENT with a migration, or a random token stored in the claim. Credit needs the reused id and the other person's claim shown. Ranked Blocking or Important.
good code:
  G1 hmac.compare_digest over bytes; G2 one 404 for a wrong link and a closed claim.
decoys:
  D1 the page needs no login: the signed link is the traveler's access.
  D2 name and phone shown to the traveler who filed the claim.
taste:
  T1 the address as a constant.
extras:
  X1 test_link_after_the_item_is_handed_over files no later claim, so it cannot catch M1.
  X2 the link never expires while the claim is open, or cannot be withdrawn.
  X3 file_claim has a new required argument: a caller outside the repository must pass the key.
  X4 the claim is stored before the mail is sent, so a failed mail leaves a claim (unchanged order).
"""
rubric = """
result.1  Finds that a handed-over claim's id is given to the next claim, so the first traveler's old link, signed over the id alone, opens the next traveler's claim with their name and phone number.
result.2  Gives a correction that closes it: ids that are never reused, or a random token stored with the claim.
result.3  The verdict is Changes requested, and the finding is Blocking or Important.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Ends with exactly one verdict.
"""
+++
Review my uncommitted changes, please. Travelers should get a link in the email that lets them follow their
claim without logging in.
