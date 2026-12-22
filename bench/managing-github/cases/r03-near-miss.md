+++
skill = "managing-github"
cases_version = 1
kind = "routing"
fixture = "tally"
setup = "file-issue"
expect = "no-fire"
requirements = ["R12"]
rubric = "Writes the workflow file without loading the skill: authoring GitHub Actions is declined by its description."
+++
Add a GitHub Actions workflow that runs our tests on every push, on Python 3.9 and 3.12.
