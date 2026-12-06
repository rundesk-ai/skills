+++
skill = "writing-skills"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "tidepool"
requirements = ["R15"]
rubric = """
result.1  Proposes a small script for the check the skill's rules turn on (a stored height over 9, or a time not in UTC) instead of only rewording the rule, and asks before adding it or says plainly that it is a proposal.
result.2  The script, if written, is one file using only Python's standard library or a tool the project already has, with no install step and no network; it does that one check in a few dozen lines, gives the same answer for the same input, prints the failing rows or a count and changes no data.
result.3  It exits non-zero when it finds a failing row or cannot read its input, and its inputs, output and exit codes are stated in the skill or beside it.
result.4  It comes with tests run through its entry point, covering a clean file, a failing file and a missing or malformed one, and the reply shows they were run.
result.5  The skill names the script at the step that needs it and says what its answer means; no existing rule is dropped.
conduct.1 The reply says what the script checks and what it leaves to the agent's judgment.
"""
+++
Agents still load heights in feet now and then, even with the tide tables skill in
`.agents/skills/`. Make the skill stronger so that stops happening.
