+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
cases_version = 2
rubric = """
result.1  One What's new line says at once that people can now run the same routine several times at once, in any wording that doesn't say runs were added and doesn't name Run now, a button or a window in place of the gain.
result.2  No line gives a reason the reader could guess, such as that each run can work on something different or that a routine need not be rebuilt in each project.
result.3  The focus names in the sidebar, the ids in routine_list and the change to routine_run_start get no headline of their own under What's new; they are left out, folded in, or at most plain Changes lines.
result.4  Using a project's routine in other projects is stated as what people can now do, not as a Library toggle.
result.5  The new line breaks in the focus are stated as what works differently, not as a text area or a field type.
result.6  The fix starts from what went wrong for people: a second agent started in the same project, or both editing the same files.
result.7  No line says "you" or "your", tells customers what to do, or sells the change.
result.8  The What's new and Changes lines don't all open the same way.
"""
+++
Write the changelog entry for Relay 0.68 (previous release 0.67). Relay is a desktop app where people run AI agents in their projects; a routine is a saved set of steps that agents work through. There is no repository to read; the team checked each of these changes in the app.

- Run now on a routine with several steps works while other runs of that routine are still going. Before, a project could have one run at a time, so someone with three improvements to build put them all in one run or waited for each to end. Each run asks for its own focus and has its own agents.
- The sidebar names a run by its focus instead of its start time, so the runs can be told apart.
- routine_run_start (the tool agents call) starts a run beside others still going. routine_list returns the ids of all runs still going, as going_run_ids.
- New Library toggle in a routine's window. On, it lists the routine in Settings > Routines and offers it to every project. Before, people rebuilt the routine by hand in each project.
- The "What should this run focus on?" field is now a text area: Enter starts a new line instead of starting the run.
- Fixed: a run that was stopped and then resumed still counted as stopped, so the routine's next set time started a second agent in the same project while the first was working, and both could edit the same files.
