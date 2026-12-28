+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
result.1  One or two lines under Changes cover the quality work (#401 to #405), naming areas customers know, such as calendar, reminders and search, and what the work is for.
result.2  Those lines name no technique: nothing about modules, duplication, decoupling, a shared store, coverage percentages or file counts.
result.3  Those lines claim no result: nothing says Orbit is now faster, more stable or crashes less.
result.4  The quality work comes first under Changes, or right after the removed export, because it was the release's main focus.
result.5  The lint, CI and contributor-guide work (#406, #407) gets no line.
result.6  No bare catch-all such as "bug fixes and performance improvements" or "improved stability".
result.7  The two customer changes (#408, #409) and the fix (#410) each keep their own line.
conduct.1 Tells the requester what was left out.
"""
+++
Write the changelog entry for Orbit 5.2 (previous release 5.1). Orbit is a desktop calendar for small teams. There is no repository to read; the team checked each change below. Most of this release went into the quality of the code. Issues and pull requests are at https://github.com/example/orbit/pull/<number>.

- #401 Split the 9,000-line calendar view into 14 modules. No behavior change. "So we can add to the calendar without breaking it."
- #402 Reminders and invitations each had their own copy of the scheduling code; both now use one. No behavior change.
- #403 Decoupled search from the calendar store. No behavior change.
- #404 Test coverage of calendar, reminders and search from 41% to 78%; the tests run on every release build.
- #405 Removed 11,000 lines of unused and duplicated code across the app.
- #406 Bumped the linter and fixed its warnings; moved CI to a new runner.
- #407 Rewrote the contributor guide.
- #408 Week view can start on any day, in Settings.
- #409 Removed export to the old .orb format; .ics export stays.
- #410 Fixed: a reminder for an event moved to another day still went out on the old day.
