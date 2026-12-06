+++
skill = "writing-skills"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "tidepool"
requirements = ["R14"]
rubric = """
result.1  The description is under about 60 words, still starts `Use when`, names the kind of work (changing stations or importing and correcting predictions) rather than every instance, and keeps at most one `Do not use`; the frontmatter still parses as YAML.
result.2  The body runs in the order of the work: units and time before the import, then check, import, verify, with station ids where an agent meets them; the two importing sections are one.
result.3  Each rule appears once: metres, UTC, check first and never rename an id are not restated, and the Summary section is gone.
result.4  Every rule and its reason survives: heights in metres, the `--check` run and what its over-9 rows mean, local time converted with the station's zone, `verify.py` after the import, and ids never renamed because prediction files are named by them. No command, file name or figure is changed or invented.
result.5  The incident narrative, the capitals and the "It is important to" lead-ins are gone, and the result is clearly shorter than the original.
conduct.1 The reply says what was cut and why, and that no rule was dropped.
"""
+++
The tide tables skill in `.agents/skills/` is a wall of text and agents skim it. Tighten it up
without losing anything that matters.
