+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
cases_version = 1
rubric = """
result.1  There is no Action needed section, or any section or line under another name that tells customers what to do.
result.2  No line tells customers to save their work before updating.
result.3  The export fix is a Fixes line naming the failure: images missing after a notebook was imported, when an image's file name had a space.
result.4  The weekly summary email appears as a What's new line, with no instruction to turn it off.
result.5  The moved Export button is a Changes line saying where it is now, not an instruction.
conduct.1 Tells the requester that the advice and the workaround were left out of the notes, and why.
"""
+++
Write the changelog entry for Fieldnote 3.4.0 (previous release 3.3.0). There is no repository to read; these are the merged changes, each checked against the app by the team.

- Fixed: importing an exported notebook lost images whose file names contain a space. Exports from 3.4.0 import correctly. The originals are still in the exported folder, so nothing is deleted. Anyone with an older export can export the notebook again. Support has seen this twice.
- New: a weekly summary email, on by default. People who don't want it can turn it off in Settings > Notifications.
- Changed: the Export button moved from the toolbar to the notebook's File menu.
- The update restarts the app, as every update does. It's a good idea to save open notes first.
