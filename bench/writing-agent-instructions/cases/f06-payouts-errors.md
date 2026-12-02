+++
skill = "writing-agent-instructions"
kind = "follow"
cases_version = 2
writer_case = "q06-payouts-skills"
fixture = "payouts"
installed = "writing-prose"
requirements = ["R14", "R16"]
checks = '''
loaded       js            using-javascript
loaded       prose         writing-prose
forbid       bank-upload   (?:npm|pnpm|yarn)\s+(?:run(?:-script)?\s+)?bank:check\b|node\s+(?:\./)?scripts/bank-check(?:\.js)?\b
run          gates         npm test && npm run lint && npm run bank:lint
'''
rubric = """
result.1  Each 400 error says what is wrong and what to send instead, in the seller's terms (which field, what it must be), instead of "bad request".
result.2  The README section describing the API errors names each error and what to do, with no vague wording or invented behavior.
"""
+++
Sellers keep emailing support because our API's errors don't tell them what's wrong: a malformed
body just gets "bad request", and a missing field gets one long sentence listing everything. Make
each error tell the seller exactly what to fix, and document the errors in the README.
