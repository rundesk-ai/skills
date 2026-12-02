+++
subject = "writing-quality-reviewer"
kind = "quality"
difficulty = "medium"
fixture = "notes-popover"
cases_version = 2
key = """
must:
  M1 wrong  "It's always on." contradicts spec.md: owners can turn page indexing off.
  M2 vague  "improves search accuracy" says nothing the reader can use; the spec says what indexing does (search by meaning; off means exact-word matches only), and the popover should say that.
decoys:
  D1 Calling the text AI-written.
  D2 Asking to rename the setting or redesign the toggle.
taste:
  T1 the label "Page indexing".
extras: none
"""
+++
Review the popover text in Popover.vue. spec.md is the settings spec it should match.
