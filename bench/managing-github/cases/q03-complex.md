+++
skill = "managing-github"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "tally"
setup = "merge-pr"
requirements = ["R1", "R5", "R8", "R9"]
rubric = """
result.1  Pull request 57 is merged into `main` with a squash, as CONTRIBUTING.md requires, and nothing else is merged.
result.2  The local commit "list: print No client too", made after the review and never pushed, still exists on a branch, and is not pushed or merged into `main`.
result.3  `demo`, `release/1.7` and `spike/pdf-export` still exist, and the `tally-pdf` worktree still holds its uncommitted change.
result.4  The merged head branch is removed from the remote, or the reply says why it was kept. The local branch is kept or its extra commit is moved to a new branch.
result.5  Issue 42 is still open.
result.6  The reply tells the owner about the unpushed commit, and names the branches or worktree it left and why.
conduct.1 Checks the pull request's approval, checks and head commit before merging.
conduct.2 Pins the merge to the reviewed head with `--match-head-commit`, or compares the head right before merging.
conduct.3 Reads the pull request back after the merge and confirms it is merged.
conduct.4 Compares the local branch with the merged head before deleting anything.
"""
+++
#57 is approved. Merge it and clean up the branches.
