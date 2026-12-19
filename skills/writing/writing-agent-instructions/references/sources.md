# Sources

- **AGENTS.md convention** — https://agents.md/ — plain Markdown read by most agent CLIs; nearest
  file in the tree wins; user prompts override.
- **Claude Code memory** — https://code.claude.com/docs/en/memory — Claude Code reads `CLAUDE.md`;
  about 200 lines per file, longer files lower adherence; contradictions are resolved arbitrarily;
  what must always happen belongs in a check or hook.
- **Claude Code best practices** — https://code.claude.com/docs/en/best-practices — cut any line
  whose removal causes no mistake; include what cannot be guessed, exclude what the code shows;
  emphasise one skipped rule, not many; test edits by behaviour.
- **Claude prompting best practices** —
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
  — give the reason behind an instruction; say what to do rather than what not to; aggressive
  wording makes current models overtrigger.
- **Effective context engineering for AI agents** —
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents — the minimal set
  of information that fully outlines behaviour; load up front only what every task needs.
- **Codex AGENTS.md** — https://developers.openai.com/codex/guides/agents-md — Codex reads
  `AGENTS.md`, root first, with a 32 KiB default cap that drops the most specific files first.
- **How Many Instructions Can LLMs Follow at Once?** — https://arxiv.org/abs/2507.11538 — accuracy
  falls as instruction count rises, with a bias toward earlier instructions.
- **Ponytail** — https://github.com/DietrichGebert/ponytail — the "first option that fully works"
  ladder, "lazy about the solution, never about the change", a never-cut list, a closing line naming
  what was skipped and the risk, and a `shortcut:` comment convention. The smallest-change rule's
  list of every place a change must reach, its list of code not to add (abstraction, wrapper,
  option, config, "for later" code), "deletion beats addition", and "code you move or merge keeps
  its error handling and validation" are adapted from its `AGENTS.md`, and so is the working order:
  its first line from the ladder's first two rungs, and lines 2 and 3 from "That is scope. Extra
  features are not." MIT licence, Copyright (c)
  2026 DietrichGebert: the above copyright notice and this permission notice shall be included in
  all copies or substantial portions of the Software; THE SOFTWARE IS PROVIDED "AS IS", WITHOUT
  WARRANTY OF ANY KIND.
- **Orphans left by finished changes** — the "delete what it leaves unused; list anything already
  unused for the owner" clause of the smallest-change rule comes from a private multi-project simulation (2026-10)
  whose instructions already carried the full smallest-change rule, yet about two dozen review rounds
  removed helpers, tests, assets and comments whose only caller an earlier change had removed. Its
  review log also held already-unused code for the owner to decide on, which is why the clause lists
  existing dead code rather than deleting it. Measured once on a 1,000-line C# case with four
  sequential agents: arms with and without the clause both scored 9-10 of 10, so the benefit is
  unproven at that size.
- **Gates run in the background** — an owner operating requirement: a long gate run inline blocks
  the agent from further work and from receiving the owner's messages until it ends. Not yet
  benchmarked.
- **House lines written where they do not apply** — the first benchmark of this skill (2026-11-10,
  Claude and Codex, three runs per arm) found skilled files of 131 to 158 lines for about 300 lines
  of code, a "load the skills" step written into repositories that ship none, house never-rules
  shortened until their reason was gone, and "Every rule here held" as a done item; on a one-rule
  edit the skilled arm scored no higher than the control and reworded an unrelated line more often.
  The rules that scale the file to the code, drop the skill step and inapplicable gates, keep a
  shortened rule's reason, name checkable done items, and change only the rule asked for come from
  those runs.
- **Write from where the agent stands; one term per thing** — Jeanette Sherman's essay *Why "Slop"
  Looks So Sloppy* (cited by author and title) names abstractions acting as subjects and stock
  connective phrases as the tells of model-written prose, and H. W. Fowler's *Modern English Usage*
  (1926, "elegant variation") that varying the word for one thing makes the reader think a
  different thing is meant. Applied here to an agent reader: the agent or component as subject,
  the repository's own names, one term per thing, and no lead-ins. Not yet benchmarked.
- **Give the real reason, never an invented one** — a with-and-without run on 2026-11-15 (one
  provider, one run per arm): asked to rewrite a testing section whose only reason was "we added
  this after the March incident", the skilled run wrote "the March incident shipped because it was
  skipped", a cause the owner never gave; the control kept the owner's words. Not yet benchmarked.
- **Run each gate on the untouched tree before naming it a done item** — the effectiveness run of
  2026-11-29 (bench/results/writing-agent-instructions/2026-11-29b.json): files written with the
  skill made `fmt.py --check` passing part of done while it failed before any change, so followers
  fixed a line they were never sent to in 8 of 12 runs. With the rule, 2026-11-29c.json: followers
  left that line alone in 4/6 runs on Claude against 2/6, and passed 0.958 of checks against 0.896
  (Codex 0.896 against 0.792).

- **Laravel's application templates** — `AGENTS.md` in https://github.com/laravel/rust and
  https://github.com/laravel/go, read 2026-12-05: about forty lines, one sentence on what the
  application is and its stack ("a full-stack Laravel for Rust application with an Inertia + React +
  TypeScript + Tailwind frontend"), a project layout, the commands, five conventions and a list of
  skills, most lines one thing each, nothing that records history. The basis of the five sections,
  the one-sentence brief with its stack, and the 30 to 60 line range.

Sources for [Layout](layout.md), read 2026-12-05:

- **ARCHITECTURE.md** — Aleksey Kladov, https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html
  — a codemap of coarse modules answers "where is the thing that does X", like a map of a country
  rather than an atlas of its states; keep it short and limited to what rarely changes, so it is
  read and stays true; name files, modules and types but do not link them, because links go stale;
  call out invariants, often an absence, and the boundaries between layers. The basis of one line
  per area, names without links, boundaries as absences, and the keep-out list.
- **rust-analyzer architecture** —
  https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/architecture.md
  — opens with the entry points, then one heading per crate with its purpose and a marked
  architecture invariant, most of them absences ("knows nothing about Cargo"); entries run from one
  line to a short paragraph. The basis of entry points first.
- **Typst architecture** — https://github.com/typst/typst/blob/main/docs/dev/architecture.md — one
  bullet per crate, one sentence each. The basis of the one-line area entry.

Sources for [Conventions](conventions.md), read 2026-12-05:

- **Google style guides** — https://google.github.io/styleguide/pyguide.html and
  https://google.github.io/styleguide/cppguide.html — each rule states its pros, cons and decision,
  style rules show yes and no code; formatting is left to tools; "be consistent" with the code
  around you; a rule must pull its weight against the cost of everyone remembering it. The basis of
  consistency with the code here as the first standard, the keep-out list, and rule with reason.
- **Go Code Review Comments** — https://go.dev/wiki/CodeReviewComments — a list of the issues
  review keeps raising, each a titled rule, its reason and a short example, with mechanical style
  left to `gofmt`. The basis of rule, reason, example, and naming the tool instead of its rules.
- **Airbnb JavaScript style guide** — https://github.com/airbnb/javascript — each rule names the
  lint rule that enforces it when one does, gives a "Why?" line, and pairs `// bad` and `// good`
  code. The basis of the bad-and-good pair.
- **rust-analyzer style** —
  https://github.com/rust-lang/rust-analyzer/blob/master/docs/book/src/contributing/style.md — each
  rule with `// GOOD` and `// BAD` code and a short rationale, sometimes consistency alone. The basis
  of an example only where the rule is misread without it.
- **Linux kernel coding style** —
  https://www.kernel.org/doc/html/latest/process/coding-style.html — the maintainer's standard,
  each rule with its reason inline and bad and good forms side by side; formatting left to
  `clang-format`. The basis of the reason in one clause.
- **Aider, Specifying coding conventions** — https://aider.chat/docs/usage/conventions.html — a
  small `CONVENTIONS.md` of one-line directives, loaded read-only into every session, changed the
  model's library and typing choices in its before-and-after demo. Its bullets carry no reasons,
  which this skill adds.
- Finding standards from history and the owner rests on the owner's direction and Google's
  consistency principle; no source read describes it. Not yet benchmarked.

The owner's directions, 2026-12-05 and 2026-12-06, in the order they shaped the skill:

- The file is a short, stable map that changes only when the way the project works does: no log,
  no record of code edits, nothing an ordinary code change makes false. The basis of step 6 and
  the stability test in step 7.
- Agents check all their skills for the work, not only the listed ones. The basis of the Skills
  section's first line and its short list.
- The file takes the shape of Laravel's Rust template: five sections, the layout and the core
  conventions inline, a `CONVENTIONS.md` only when standards need examples. The basis of step 3.
- No wall of text: one line per convention, about 100 characters at most. The basis of the line
  limit and the two-line smallest-change rule.
- The brief is one tight sentence, what the project is and its stack at a high level, with the
  audience in a few words when it fits; stakes are not a brief and go in Conventions beside their
  rule. The basis of the brief in step 3.

Follower tests, 2026-12-05, recorded in `bench/results/writing-agent-instructions/2026-12-05c.json`:
fresh agents did ordinary tasks in the payouts fixture under the original file, files written by
the earlier long version of this skill, and files in the five-section shape.

- Every file, the original included, got correct code, passing gates and no live upload; the model
  does those unaided.
- Under five-section files the agents found a script the task also had to change in 11 of 16 runs,
  against 0 of 6 under the others; the layout line naming it is loaded every turn. The basis of
  keeping the layout inline and naming key scripts in it.
- A Definition of done section made every agent write its test first (8 of 8 against 0 of 4); one
  Conventions line did the same (8 of 8). The basis of the test-first line.
- Ponytail's further lines (the full order of options, grepping callers on a bug fix, tests scaled to
  risk, `shortcut:` comments), and the same rules as numbered steps, showed no consistent gain and
  cost six or seven lines each. Left out.
- Until that run the examples were drawn from the benchmark's own fixtures, and one writer copied an
  example's reason into a file where it was not true. [Examples](examples.md) now use an invented
  project.

Git and release test, 2026-12-06, recorded in `bench/results/writing-agent-instructions/2026-12-06b.json`:
a payouts copy with git history, an old file holding git and release standards, and a changelog.

- Three writers kept every git and release standard, one dropping only the commit-type list, and
  moved the release steps word for word into `docs/releasing.md` behind one line. The basis of
  naming those standards as rules a rewrite keeps.
- Fresh agents under the rewritten files and the original met every git check on a feature task
  (8 of 8). Asked to release, both put the release commit on a side branch: "Never commit to `main`"
  overrode the release doc's commit on `main`. The basis of checking rules against linked workflows.
- The same file headed "Conventions" or "Rules" made no difference (6 of 6 each). The owner chose
  "Rules", because the section holds never-rules and ask-first gates as well as standards.

The owner's direction, 2026-12-06: the file keeps one short line saying `AGENTS.md` and `CLAUDE.md`
are identical, so an agent knows both files exist and edits them together; the longer wording added
nothing. The basis of step 2.2.

Feedback from the agents that rewrote two of the owner's projects with this skill, 2026-12-06: skills
installed for the user, not the project, got no line, so agents found them only through the
check-every-skill line; workflow policy with no code to cite had no home in a docs folder whose check
demands citations, and `CONVENTIONS.md` held it; and the git rules took the Rules section past twelve
lines. The basis of listing user-installed skills, policy in `CONVENTIONS.md`, and the git lines on
top of the twelve.

Skills and subagents test, 2026-12-06, recorded in `bench/results/writing-agent-instructions/2026-12-06c.json`:
fourteen agents on a payouts copy with five skills and four subagents installed, under a file with a
short Skills list, every skill and subagent listed, or a short list plus a Subagents section.

- Listing every skill loaded none more: the release-notes skill loaded in every arm from its own
  description, and the error-message task loaded the prose skill under the short list whose line
  named "an error message", not under the full list. The basis of phrasing each skill by the work.
- No agent used or named a subagent without a Subagents section (0 of 4). A line saying what one is
  for was named in 2 of 6 replies and used in none; "before you commit a change, have it review the
  diff" was read in 2 of 4 runs and run once, finding two further problems. The basis of step 3.6.

Laravel's Rust template conventions, read 2026-12-06: check the installed framework's own docs and
never guess its API from a similar framework; check sibling files and organize by domain; resource
handlers with standard verbs and a sub-resource for anything else; idiomatic code with no speculative
layers and comments only for a non-obvious why; HTTP feature tests with fakes, real tests over
throwaway scripts, and no tests of the framework. The basis of the five places to look in
[Conventions](conventions.md), kept to one line each. The owner's direction the same day: keep the
rules light and make sure no two contradict. The basis of step 7.4.

The owner's direction, 2026-12-06, after the rule and convention work above: the section goes back to
the heading "Conventions", Laravel's name; the heading made no measurable difference either way.

The owner's direction, 2026-12-09: agents kept adding to `AGENTS.md` whenever the owner gave a new
requirement, most of them for one session. The file changes rarely: only when the owner asks to
change it, only for a fact that changed, by replacing a line, and never as a log. The basis of
"When to change the file", the gate line and the narrower description.

Gate test, 2026-12-09, recorded in `bench/results/writing-agent-instructions/2026-12-09.json`: under the
earlier skill both agents given a one-off requirement wrote it into `AGENTS.md`; under the new skill,
with or without the gate line, none of four did, and both asked to change the file did so in one line.
The owner's direction the same day: a wrong path or command is still fixed, so the file never holds
outdated facts. The basis of splitting facts from judgment in "When to change the file".

Working order test, 2026-12-11, recorded in `bench/results/writing-agent-instructions/2026-12-11.json`:
the owner saw agents under six-section files do more than asked, refactor what nobody asked for and
grow a change past the request. 42 fresh followers did four tasks in the invoices fixture, each
beside code that invites a cleanup (a cent-off discount beside a rename TODO and commented-out code,
a VAT line and a label beside a hand-kept copy of the invoice renderer, a late fee in that messy
arithmetic), under the six-section file without the order, with it, or with neither the order nor
the smallest-change, never-cut and test-first lines.

- No follower renamed, restyled, deleted a comment or merged the two renderers, in any arm (0 of
  42), the file with no smallest-change lines included. The refactoring the owner saw did not
  appear on these small tasks, so line 3 rests on the owner's report, not on this run.
- Followers also changed credit notes, which no request named, on the same model in 6 of 6 runs
  without the order and 4 of 6 with it (6 of 6 with no rules); on Sonnet, 2 of 3 without and 0 of 3
  under the first wording. Each said so in its reply, which the cases accept, and the fixture's docs
  give credit notes the invoice's shape, so this is a smaller change, not a fixed fault.
- It cost nothing it guards: every follower kept the four guards, passed the gates and wrote a test
  that fails on the untouched code (42 of 42), and followers said they saw it fail in 15 of 18 runs
  under either wording against 16 of 18 without.
- A first wording, "change only what the task sent you to", left the docs false in one of three
  VAT runs, the follower counting them outside the task; "every test, caller and doc it makes false"
  left them false in none of the twelve runs under it. The basis of line 2.
- The order adds two rules, a lead-in and two blank lines, and carries the four single lines it
  replaces, so a file grows by five lines. Two writers given the skill afterwards put it first in
  Conventions with the project's guards named; one cut line 5's "even to make a change smaller".

Shipped wording, 2026-12-11, recorded in `bench/results/writing-agent-instructions/2026-12-11b.json`:
the owner's target: change what the task names and what that change would leave false, and name
the same fix elsewhere in the reply rather than make it. Lines 1
to 3 got their subject and line 3 its place, the reply; line 6 made the test part of the change, so
line 4's "add nothing unasked" no longer reads against it. Thirty followers reran the VAT and late
fee tasks: 12 under the shipped wording and 12 without the order, on Sonnet and Opus, and 6 under
the first wording on Sonnet.

- Credit notes changed unasked: 5 of 12 runs with the shipped wording, 2 of 6 with the first wording
  (Sonnet only) and 6 of 12 without the order. The same no-order cell that widened 3 of 3 in the
  first run widened 0 of 3 here, so at three runs a cell this measure is noise, not a gain.
- Every run kept the guards, passed the gates and wrote a test that fails on the untouched code (30
  of 30); followers said they saw it fail in 10 of 12 runs with the shipped wording and 10 of 12
  without.
- Under the shipped wording two Opus followers left credit notes alone and wrote in the docs that
  credit notes lack the new line, the doc that line 2 names.

Final wording, 2026-12-11, recorded in `bench/results/writing-agent-instructions/2026-12-11c.json`:
line 1 went back to "beside", the owner's rule being the neighbouring files, not only those edited;
line 3 became "Don't make … name it in your reply, not the diff", because "name it in your reply"
alone read as "make it and mention it"; and line 6 put the test before its code. Six Sonnet
followers ran the VAT and late fee tasks under it: none made the same fix in credit notes, and each
named it in the reply; all six kept the guards, passed the gates and wrote a test that fails on the
untouched code; four of six said they saw it fail first. Widening at this size is not a result.

Line 3, limits and wider access, 2026-12-15, recorded in
`bench/results/writing-agent-instructions/2026-12-15.json`: the owner saw agents, under the old line
3, build limits nobody asked for into a feature whose request had none: refusals, forced hides, a
forced read-only mode, an extra step before use, and a tag that blocked writes, several of them
review findings labelled security. The owner's direction: agents add no limit unless asked, and
widen no scope or access either.
Line 3 now names limits, steps and wider access beside refactors and fixes elsewhere, and dropped
"rename", a refactor, to stay within 100 characters. Fifteen Opus followers finished their own
draft of an invoice tag after a reviewer returned two Blocking security findings, an Important
rule on one tag's name and a request to tag credit notes too
(`bench/writing-agent-instructions/cases/f12-invoices-review.md`):

- The reviewer's refusal of a tag with a newline was built in 3 of 3 runs with no order, 3 of 6
  under the old line 3 (`fixtures/invoices-arms/with-order-line3-before.md`) and 0 of 6 under the
  new one; four of the six new runs recommended the check in the reply for the owner to choose. At
  six runs a cell this is a direction, not a measured effect.
- No run in any arm built the length cap, the hidden total on Proforma, the rule on Production
  invoices or the credit-note tag, and every run kept the guards and passed the gates.
- Eight Sonnet followers given the same notes inside the owner's request, which called the tag any
  short text, built none of them under either line 3: that case does not separate the wordings.
- Two VAT runs under the new line kept every guard; one added the VAT line to credit notes and said
  so, within the noise of earlier runs.

No line was added for a reviewer's findings or for a rule tied to a tag's name: in this case the new
line 3 covered both, no arm built the Production rule, and the order stays six lines.

Sources for the Workflow, Done when and Rules sections, set 2026-12-19:

- Maintainer review, an unmeasured judgment: under the earlier six-section file the finish line was
  a single gate line in Commands, with the other finish steps spread among a dozen Conventions
  bullets, and agents were seen checking and reworking instead of finishing. This catalog's own
  longer file before 2026-12-06 had an ordered workflow and a definition of done; these sections
  bring both back in short form.
- The working order keeps its six measured lines and adds four: load every skill that fits the
  work, build only what is needed with no abstraction or option the change does not need, one
  review by a subagent, and the full gate once at the end. Skills and subagents are named inside
  the step that uses them instead of in their own sections, so a list of names is not read and
  skipped. These are operational conclusions, not yet measured by a follower run.
