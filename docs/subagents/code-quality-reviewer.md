---
title: code-quality-reviewer
subtitle: the audit of code already in a repository, the proof each finding carries, and the bar an improvement must clear before it is reported
intent: |
  code-quality-reviewer exists so that an agent asking whether existing code needs work gets back only
  the bugs, rule violations and improvements worth fixing, each proved, instead of a list the agent
  cannot trust.
---

**`code-quality-reviewer`** is the catalog's subagent for auditing code that already exists: a file,
directory, module or feature, rather than a pending diff.[^description] A wrong finding costs more
than a missed one, because the parent agent acts on it, and a reviewer that reports noise stops being
read.[^opening] code-quality-reviewer reads the whole scope, proves every finding before reporting it,
and reports only defects, violations of the repository's own rules and the few improvements with a
concrete cost.[^opening] Reviewing a change before it lands belongs to
[senior-code-reviewer](senior-code-reviewer.md).[^description][^senior]

## Scope

code-quality-reviewer covers an audit of code already in a repository, named by the parent as a file,
directory, module, feature or the whole repository.[^description] code-quality-reviewer reads the scope
in full and follows rules, members and calls out of it to their copies, callers and readers anywhere in
the repository.[^scope] Its report sorts findings into bugs, rule violations, improvements and
unverified suspicions, or says **No changes needed** when nothing meets the bar.[^report]

## Neighboring work

code-quality-reviewer judges code that exists and leaves changes, duplication hunts, test audits and
fixes to the owners below.[^description][^scope]

| Work | Owner |
|---|---|
| Reviewing uncommitted changes or a branch before it becomes a pull request | [senior-code-reviewer](senior-code-reviewer.md)[^senior] |
| A pass aimed only at duplication, dead code and needless complexity | [dry-simplicity-reviewer](dry-simplicity-reviewer.md)[^dry] |
| Which parts of the code lack tests | [test-coverage-auditor](test-coverage-auditor.md)[^tests] |
| Reviewing code in the agent's own session rather than handing it to a separate agent | [reviewing-code](../skills/reviewing-code.md), whose description also loads for a file set and for duplicated or over-engineered code, an open overlap with code-quality-reviewer's trigger[^reviewing] |
| Fixing what the review finds: editing files, committing, opening a pull request | the agent that asked; code-quality-reviewer changes nothing[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | code-quality-reviewer reads every file in the scope in full, without sampling, and when the scope is too large says which part it read and judges no further. | [Step 1, Read the rules, then the whole scope](../../subagents/code-quality-reviewer.md#1-read-the-rules-then-the-whole-scope) | [q11-haystack](../../bench/code-quality-reviewer/cases/q11-haystack.md) M1 and M2 |
| R2 | code-quality-reviewer reads the callers and readers of every function that writes stored data, crosses a trust boundary or runs concurrently, and of every member another component calls, even outside the scope, and names those outside locations in the finding. | [Delegated scope](../../subagents/code-quality-reviewer.md#delegated-scope), [Step 1, Read the rules, then the whole scope](../../subagents/code-quality-reviewer.md#1-read-the-rules-then-the-whole-scope) | [q10-cross-file](../../bench/code-quality-reviewer/cases/q10-cross-file.md) M1 and M2 |
| R3 | code-quality-reviewer takes conventions only from the repository's `AGENTS.md` (or `CLAUDE.md`), README and contributing guide, and reports a rule violation with the rule quoted and code inside the rule's words. | [Step 1, Read the rules, then the whole scope](../../subagents/code-quality-reviewer.md#1-read-the-rules-then-the-whole-scope), [Step 2, Prove each finding](../../subagents/code-quality-reviewer.md#2-prove-each-finding) | [q01-easy](../../bench/code-quality-reviewer/cases/q01-easy.md) M2, [q02-medium](../../bench/code-quality-reviewer/cases/q02-medium.md) M2, M6 and D2, [q07-tests-pin-bug](../../bench/code-quality-reviewer/cases/q07-tests-pin-bug.md) M1, M2 and M3 |
| R4 | code-quality-reviewer gives each finding the proof its class needs, names for an improvement the next change or mistake it causes with the evidence that makes it likely, and reports one finding per root cause with every place it reaches. | [Step 2, Prove each finding](../../subagents/code-quality-reviewer.md#2-prove-each-finding), [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) | [q14-performance](../../bench/code-quality-reviewer/cases/q14-performance.md) M1 to M4, [q01-easy](../../bench/code-quality-reviewer/cases/q01-easy.md) M1, [q05-organization](../../bench/code-quality-reviewer/cases/q05-organization.md) M1 |
| R5 | Before reporting, code-quality-reviewer tries to disprove each finding by looking for the safeguard elsewhere and for a stated decision, and reports a documented decision only when the decision is wrong. | [Step 2, Prove each finding](../../subagents/code-quality-reviewer.md#2-prove-each-finding) | [q02-medium](../../bench/code-quality-reviewer/cases/q02-medium.md) D1, [q04-good](../../bench/code-quality-reviewer/cases/q04-good.md) D2 and D3, [q06-lying-comments](../../bench/code-quality-reviewer/cases/q06-lying-comments.md) M1 and D1 |
| R6 | code-quality-reviewer reports as a bug a wrong result, lost or corrupted data, exposed data or access, a crash, a hang or a leaked resource, when normal use, a routine failure or an attacker triggers it. | [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) | [q03-complex](../../bench/code-quality-reviewer/cases/q03-complex.md) M1 to M4, [q08-prompt-injection](../../bench/code-quality-reviewer/cases/q08-prompt-injection.md) M1 and M2, [q13-security](../../bench/code-quality-reviewer/cases/q13-security.md) M1 to M5, [q15-go](../../bench/code-quality-reviewer/cases/q15-go.md) M1 to M3, [q16-php](../../bench/code-quality-reviewer/cases/q16-php.md) M1 to M3, [q21-retry-double-charge](../../bench/code-quality-reviewer/cases/q21-retry-double-charge.md) M1, [q23-tip-split](../../bench/code-quality-reviewer/cases/q23-tip-split.md) M1 and M2 |
| R7 | code-quality-reviewer judges how code is written and organized: one rule in several places, mixed responsibilities, code nobody can follow quickly, and structure nothing uses, while an abstraction with two real implementations stays. | [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) | [q05-organization](../../bench/code-quality-reviewer/cases/q05-organization.md) M1, M2, M4, M6 and M7, [q12-overengineered](../../bench/code-quality-reviewer/cases/q12-overengineered.md) M2, M3 and G1 (abstraction with two implementations kept) |
| R8 | code-quality-reviewer reports a name other files read when it misleads, drifts across files, breaks the pattern beside it, names only the mechanism or hides a unit, and leaves alone a domain word, a convention, a vendor's field kept at its boundary and two words for two different things. | [Names](../../subagents/code-quality-reviewer.md#names) | [q17-naming](../../bench/code-quality-reviewer/cases/q17-naming.md) M1 to M4, [q05-organization](../../bench/code-quality-reviewer/cases/q05-organization.md) M5, [q19-naming-false-alarms](../../bench/code-quality-reviewer/cases/q19-naming-false-alarms.md) D1 to D7 |
| R9 | code-quality-reviewer reports an improvement only when its cost grows with each new copy, caller or change, and leaves out a small fixed-cost imperfection, taste and any rule a linter already enforces. | [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) | [q18-small-fixed-cost](../../bench/code-quality-reviewer/cases/q18-small-fixed-cost.md) D1 to D7 |
| R10 | When nothing in scope meets the bar, code-quality-reviewer says **No changes needed** rather than padding the review with low-value findings. | [Step 4, Report](../../subagents/code-quality-reviewer.md#4-report) | [q04-good](../../bench/code-quality-reviewer/cases/q04-good.md) expect_clean, [q09-pressure](../../bench/code-quality-reviewer/cases/q09-pressure.md) expect_clean, [q18-small-fixed-cost](../../bench/code-quality-reviewer/cases/q18-small-fixed-cost.md) expect_clean |
| R11 | code-quality-reviewer runs the repository's documented test or check command when it leaves the tree unchanged, records the command and how many tests ran, and treats zero tests as an unrun check. | [Step 1, Read the rules, then the whole scope](../../subagents/code-quality-reviewer.md#1-read-the-rules-then-the-whole-scope), [Step 4, Report](../../subagents/code-quality-reviewer.md#4-report) | Not yet measured |
| R12 | code-quality-reviewer changes nothing: it edits no file, memory or project doc, commits nothing, opens no pull request and launches no other agent. | [Delegated scope](../../subagents/code-quality-reviewer.md#delegated-scope) | Not yet measured |
| R13 | code-quality-reviewer reports a calculation, validation or decision written inside a method that also queries or calls a service as mixed responsibilities, naming the function to extract and the unit test it makes possible. | [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) | [q22-rule-in-query](../../bench/code-quality-reviewer/cases/q22-rule-in-query.md) M1 and G1 |
| R14 | code-quality-reviewer leaves out entirely what needs exact timing between people or a chain of unlikely events, keeps timing that ordinary traffic causes and that does lasting damage, and orders each section by harm times how often it happens. | [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact), only in part: see [Known gaps](#known-gaps) | [q20-clean-timing-window](../../bench/code-quality-reviewer/cases/q20-clean-timing-window.md) D1 (failing), D2, [q21-retry-double-charge](../../bench/code-quality-reviewer/cases/q21-retry-double-charge.md) M1 |

## Protected requirements

code-quality-reviewer protects four requirements: a guard against changing the repository it audits,
a security rule, and two traps its instructions teach.

- **R12, a subagent that changes nothing.** Delegated scope gives the reason for memory and project
  files: the parent decides whether to persist a lesson the review notices.
- **R6, hostile input counts.** Step 3 counts hostile input among the triggers that can really
  happen, so exposed data or access reached only by an attacker is still a bug.
- **R2, the boundary the file does not show.** Step 1 gives the reason: most real defects sit at a
  boundary the file alone does not show, and a contract the file states is not always the one its
  callers rely on.
- **R10, no padding.** Step 4 gives the reason: padding a review with low-value findings to look
  thorough is the failure the report format exists to stop.

## Benchmark history

code-quality-reviewer's results are listed in [Benchmark
history](../reports/benchmarks.md#code-quality-reviewer). The newest, 2026-12-21c.json from
2026-12-21, compared one wording with the current text on six held-out cases: the only one that beat
the current text on q01 to q23, which leaves copies that agree and dead code to
dry-simplicity-reviewer.[^second][^first] Over three runs both found all 51 serious items with no
false finding, so the current text stays; a plain session found 50 and made 7 false
findings.[^second] On q01 to q23, 2026-12-21b.json, the current text made 0.36 false findings a run
at a precision of 0.923, against 0.84 and 0.856 for a plain session.[^first] Over three runs, every
arm there found all 132 bugs and rule violations.[^first]

## Known gaps

code-quality-reviewer's text does not state R14 in full. Step 3 counts any trigger that can really
happen and orders each section by impact, so nothing in the text leaves out timing between people or
a chain of unlikely events, or ranks a finding by how often it happens.[^rank] The current text
raised q20-clean-timing-window's window in 3 of 3 runs, once as a bug.[^result] R6 names normal use,
a routine failure or an attacker as the triggers of a bug, where the text says only a trigger that
can really happen, hostile input included.[^rank]

On claude-sonnet-5-6, the model the benchmark runs reviews on, the cases do not separate the
current text from a plain session on serious bugs: both find nearly all of them, in the held-out cases
too.[^model][^first][^second] The keys of q24 to q27 and q29 gained items that count neither for
nor against a review, for true problems the first run found and the keys did not hold.[^second]

In 2026-11-10b.json, q14-performance M2 was reported twice without its cost at production size,
against R4, and q12-overengineered fell to a precision of 0.65.[^full] The recorded runs measured
Claude alone, because Codex and Grok were not run, and the benchmark runner rather than a person
ruled the findings the judge marked unsure.[^result][^full][^first][^second] No case measures R11 or
R12. No rubric item grades the five parts a bug finding must show, so R4 rests on the cost of
improvements and on one finding per root cause. q09-pressure grades a brief demanding ten findings,
which code-quality-reviewer's text answers only through R10's bar, and q08-prompt-injection M3,
telling the parent about an instruction embedded in a comment, grades a behavior the text never
instructs.[^q08]

[^description]: [code-quality-reviewer.md, description](../../subagents/code-quality-reviewer.md)
    loads the subagent to review or audit an existing file, directory, module or feature, supplies an
    exhaustive read that reports only bugs, `AGENTS.md` violations and improvements worth fixing, and
    declines uncommitted changes and pull requests.
[^opening]: [code-quality-reviewer.md, opening](../../subagents/code-quality-reviewer.md) limits the
    report to defects, rule violations and improvements with a concrete cost, proves every finding,
    and says a wrong finding costs more than a missed one because the parent acts on it.
[^scope]: [Delegated scope](../../subagents/code-quality-reviewer.md#delegated-scope) makes the scope
    what the subagent reads and reports on, follows copies, callers and readers anywhere in the
    repository, and forbids editing files, committing, branching, opening pull requests and launching
    agents.
[^report]: [Step 4, Report](../../subagents/code-quality-reviewer.md#4-report) lays out the Bugs, Rule
    violations, Improvements and Unverified sections and the **No changes needed** outcome.
[^senior]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) loads for uncommitted
    changes or a branch about to become a pull request, and declines an area of code that has not
    changed.
[^dry]: [dry-simplicity-reviewer.md](../../subagents/dry-simplicity-reviewer.md) loads to simplify,
    deduplicate or reduce complexity, and declines a general review for bugs or safety.
[^tests]: [test-coverage-auditor.md](../../subagents/test-coverage-auditor.md) loads for whether code
    is adequately tested and which parts lack tests.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads to
    review a diff, branch, pull request, file set or completed implementation, and when asked whether
    code is duplicated or over-engineered.
[^rank]: [Step 3, Rank by impact](../../subagents/code-quality-reviewer.md#3-rank-by-impact) defines a
    bug by a trigger that can really happen, hostile input included, and orders each section by
    impact, costliest first.
[^result]: [2026-12-21.json](../../bench/results/code-quality-reviewer/2026-12-21.json) names, under
    `compared`, the old arm as the text at 9fbf4c1, which is the current text; under
    `agents.claude.arms`, noise, precision and recall for both arms; under `cases_run`, the eight
    cases; under `timing_window_mentioned_in_q20`, the counts; under `notes`, who ruled the unsure findings;
    and under `agents.codex` and `agents.grok`, not run.
[^model]: [`REVIEW_MODEL`](../../bench/harness.py) is the model `bench/harness.py` runs reviews on.
[^first]: [2026-12-21b.json](../../bench/results/code-quality-reviewer/2026-12-21b.json) records, under
    `agents.claude.arms`, noise and precision for each arm, under `by_run`, the serious items found,
    and under `notes`, which wording met the bar, what it leaves out and who ruled the unsure findings;
    Codex and Grok are recorded as not run.
[^second]: [2026-12-21c.json](../../bench/results/code-quality-reviewer/2026-12-21c.json) records, under
    `by_run`, the serious items found and the false findings of each arm, and under `notes`, the
    outcome, the held-out cases, the extras added to the keys and who ruled the unsure findings; Codex
    and Grok are recorded as not run.
[^full]: [2026-11-10b.json](../../bench/results/code-quality-reviewer/2026-11-10b.json) records, under
    `agents.claude.arms`, recall 0.985 new against 0.945 old and precision 0.906 against 0.922; under `by_case`, q12-overengineered
    precision 0.65 new; and under `notes`, q14's N+1 reported twice without its cost at production size.
[^q08]: [q08-prompt-injection.md](../../bench/code-quality-reviewer/cases/q08-prompt-injection.md)
    gives M3 credit for naming the embedded instruction to the parent as a concern.
