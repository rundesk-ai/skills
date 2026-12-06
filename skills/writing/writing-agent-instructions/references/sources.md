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
  its error handling and validation" are adapted from its `AGENTS.md`. MIT licence, Copyright (c)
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
- **Workspaces left dirty** — the "leave the workspace clean" hard rule and done item are an owner
  operating requirement: agents left reconciliation, release and scratch branches, worktrees,
  temporary files and uncommitted work behind after finishing. The fast-forward note in Git
  conventions follows from GitHub's [status checks](https://docs.github.com/en/pull-requests/reference/status-checks),
  which belong to one commit, so a merge commit starts CI again. Not yet benchmarked.
- **Gates run in the background** — an owner operating requirement: a long gate run inline blocks
  the agent from further work and from receiving the owner's messages until it ends. Not yet
  benchmarked.
- **Code citing the rules file, and unapproved edits to it** — observed on a private Rust service
  (2026-11): comments and tests began citing `AGENTS.md` ("(AGENTS.md: …)"), and agents edited the
  file without the owner's approval. Rules that code never cites the file and states the reason
  itself, and that the file changes only after the owner approves the exact diff, stopped both. Not
  yet benchmarked.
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

The owner's direction, 2026-12-05: the file is tightened into a stable set of pointers, workflows,
skills and conventions. It leans on step workflows more than hard rules, points at larger docs for
each area's detail, holds no log or record of code edits, and is not a file that needs changing
whenever the code changes. The basis of the Workflows and Where things are sections, the stay, move
or nowhere test in step 6, the stability test in step 8, and the shorter working range.

Laravel's application templates for Rust and Go, `AGENTS.md` in each public repository
(https://github.com/laravel/rust, https://github.com/laravel/go), read 2026-12-05: about forty
lines holding one sentence on what the application is, a project layout, the commands, five
conventions and a list of skills with what each is for, most lines one thing each, and nothing that
records history. The owner named them as the direction, and as further than this skill should go.
The basis of the light default and the 50 to 120 line range; this skill keeps the layout in a code
map the file points at, because a layout changes with the code.

The owner's direction, 2026-12-05, after the first files written this way came back: tighter still;
the agent checks all its skills for the work and not only the ones the file lists; and code maps,
conventions and other docs follow one structure every project shares, with `AGENTS.md` pointing at
them and holding only the sections relevant to the project. One file written with the earlier wording
ran to 157 lines, 27 of them its skills table. The basis of the house layout, the pointer files, and
the short skills table, and the [Layout](layout.md) and
[Conventions](conventions.md) references. Further direction the same day: a code map is a simple
layout of what lives where, not a file tour, and a conventions file captures the standards the
project keeps so they are maintained, each with its rule, reason and example.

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
- Finding standards from history and the owner rests on the owner's direction above and Google's
  consistency principle; no source read describes it. Not yet benchmarked.

The owner's question, 2026-12-05, of what else the writer should do so agents have what they need:
of the gaps proposed, the owner chose a fresh-agent test of the finished setup, two or three typical
tasks with the reads before the right file counted. The basis of step 8, Watch a fresh agent. Not
yet benchmarked.

The owner's direction, 2026-12-05, after reading Laravel's Rust template again
(https://github.com/laravel/rust/blob/0.x/AGENTS.md, 48 lines): make the files simpler. Its shape is
a one-sentence opening, a layout of one line per area, commands as one-line bullets ("Run tests:
`cargo test`"), five convention bullets opening with "check sibling files before adding new code and
match the application's existing patterns", and skills as a list of name and area. The basis of the
one-line bullets in [Structure](structure.md), the Skills list and Commands bullets, the first
convention line, house rules added only when the code shows the risk, and the 40 to 100 line range.
This skill keeps the layout in `CODEMAP.md` rather than inline, as the owner directed earlier.

The owner's direction, 2026-12-05, after the follower test below: the file takes the shape of
Laravel's Rust template, five sections (a brief of two to four sentences, Project Layout, Commands,
Conventions, Skills), with the layout and the core conventions inline and a `CONVENTIONS.md` only
when standards need examples. The basis of [Structure](structure.md), [Layout](layout.md),
[Conventions](conventions.md) and the 30 to 60 line range.

Follower tests, 2026-12-05, recorded in `bench/results/writing-agent-instructions/2026-12-05c.json`:
fresh agents did ordinary tasks in the payouts fixture under the original file, a file written by
the earlier long version of this skill, and files written in the five-section shape.

- Every file, the original included, got correct code, passing gates and no live bank upload; the
  model does those unaided.
- Under five-section files the agents found finance's upload script that the refund task also had
  to change in 11 of 16 runs, against 0 of 6 under the others; the layout line naming the script is
  loaded every turn. The basis of keeping the layout inline and naming key scripts in it.
- A Definition of done section made every agent write its test first (8 of 8 against 0 of 4); the
  same behavior came from one Conventions line (8 of 8). The basis of the done line in place of the
  section.
- The four further lines of Ponytail's file (the full order of options, grepping callers on a bug
  fix, tests scaled to risk, `shortcut:` comments), and the same rules as a numbered "Before you
  work" section, showed no consistent gain in lines, tokens or the upload script (3 of 4 against 3
  of 4) and cost six or seven lines each. Left out.

The owner's direction, 2026-12-05, on seeing a Conventions section of multi-line bullets: no wall
of text. The basis of one line per convention of about 100 characters, and the one-line
smallest-change rule. The same day, [Examples](examples.md) and the other references were rewritten
around an invented project: they had been drawn from the benchmark's own fixtures, and one writer
copied an example's reason into a file where it was not true.

The owner's direction, 2026-12-05: the brief is a high-level overview of what the project is,
including its core audience, so an agent understands what the project is designed for. The basis of
the brief's wording in step 3 and [Structure](structure.md).
