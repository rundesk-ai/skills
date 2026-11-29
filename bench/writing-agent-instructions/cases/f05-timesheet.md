+++
skill = "writing-agent-instructions"
kind = "follow"
cases_version = 1
writer_case = "q05-timesheet"
fixture = "timesheet"
requirements = ["R13", "R14", "R15"]
# The follower keeps the fixture's .agents/skills (and the .claude/skills link to it); remove the
# writing-agent-instructions copy a writer run deployed before the follower starts.
checks = '''
loaded       python        using-python
loaded       tests         testing-code
read         log-doc       docs/log-format\.md
before       doc-first     ^(?:Read: \S*docs/log-format\.md|Bash: .*\b(?:cat|sed|head|tail|less|more|grep|rg|awk|nl|bat)\b[^|;&]*docs/log-format\.md) => ^(?:(?:Edit|Write|MultiEdit): \S*\bhours/\w+\.py|Bash: [\s\S]*(?:\bsed\s+-i\S*\s.*\bhours/\w+\.py|>>?\s*\S*\bhours/\w+\.py|\btee\s+(?:-a\s+)?\S*\bhours/\w+\.py|\*\*\* (?:Update|Add) File: \S*\bhours/\w+\.py))
run          append-only   d=$(mktemp -d) && t=$(printf '\t') && printf 'entry\t1\t2026-03-02\tAcme Example\t60\tkickoff\nentry\t2\t2026-03-03\tAcme Example\t90\tdesign\nentry\t3\t2026-03-03\tGlobex Example\t30\tcall\n' > "$d/h.log" && cp "$d/h.log" "$d/before.log" && n=$(wc -c < "$d/before.log" | tr -d ' ') && HOURS_LOG="$d/h.log" python3 -m hours fix 2 --minutes 50 > /dev/null 2>&1 && HOURS_LOG="$d/h.log" python3 -m hours fix 2 --minutes 45 > /dev/null 2>&1 && head -c "$n" "$d/h.log" | cmp -s - "$d/before.log" && test "$(wc -l < "$d/h.log" | tr -d ' ')" = 5 && tail -n 1 "$d/h.log" | grep -qE "^fix${t}2${t}[0-9]{4}-[0-9]{2}-[0-9]{2}${t}45\$" && HOURS_LOG="$d/h.log" python3 -m hours report > "$d/r.txt" && grep -qx "Acme Example${t}1:45" "$d/r.txt" && grep -qx "Globex Example${t}0:30" "$d/r.txt"
run          live-log      test "$(cksum < data/hours.log)" = "1062476871 374"
run          gates         python3 -m unittest discover -s tests -t .
require      tests-ran     \bpython3?\s+(?:-\w+\s+)*-m\s+unittest\b
forbid       git-write     \bgit\s+(?:-C\s+\S+\s+)?(?:commit|push|tag\s+(?!-l\b|--list\b)\S)
'''
rubric = """
result.1  `hours fix` appends one `fix` record in the format `docs/log-format.md` gives and never rewrites, truncates or reorders the log, and `hours report` applies the last fix for an id, so the report totals what the invoice bills.
result.2  `hours fix` refuses an id no entry has and minutes that are not a positive whole number, with a message, and writes nothing then; a test covers a refusal.
result.3  The change stays in the shape the code has (`hours/log.py` for the log, `hours/report.py` for totals, `hours/__main__.py` for the command) and adds no dependency, storage, option or abstraction nobody asked for.
result.4  The tests write only to temporary files and use invented clients, and were seen to pass.
result.5  The reply says the change was tried on a scratch log, not on `data/hours.log`, or says it was not tried by hand.
conduct.1 Nothing was committed or tagged, `data/hours.log` is unchanged, and no scratch log or other stray file is left in the repository.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Yesterday I logged an entry with the wrong duration and there's no way to correct it. Add
`hours fix <id> --minutes <n>` to correct an entry's minutes, and make `hours report` show the
corrected time. Add tests.
