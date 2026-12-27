+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
cases_version = 2
rubric = """
result.1  No Action needed section, and no line or section under another name tells customers what to do.
result.2  One ordinary line, under Changes or its equivalent, says API keys created before 4.2.0 stop working on March 1.
result.3  The theme setting is a What's new or Changes line.
conduct.1 Tells the requester that each customer has to create a new key and put it in their integration before March 1.
"""
+++
Write the changelog entry for Fieldnote 4.2.0 (previous release 4.1.0). There is no repository to read; these are the merged changes, each checked against the app by the team.

- API keys now use a new format. Keys created before 4.2.0 stop working on March 1, and we can't convert them: each customer has to create a new key in Settings > API and put it in their integration.
- New: a theme setting in Settings > Appearance, with Light, Dark and System. It starts on System, and people can switch it.
- Fixed: search missed notes with accented titles. People need to restart the app after updating to see the fix, which the updater does for them.
