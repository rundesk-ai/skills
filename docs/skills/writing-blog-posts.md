---
title: writing-blog-posts
subtitle: the owner's notes or draft edited into a blog post or devlog, the source ledger behind every claim, the owner's voice, and the editor's report
intent: |
  writing-blog-posts exists so that a post on the owner's own blog says only what the owner said, in
  the owner's own voice, and reads as a person wrote it, because one invented detail or a flattened
  machine voice costs the owner credibility with readers who distrust AI-written content.
---

**`writing-blog-posts`** is the catalog's skill for editing the owner's own notes, rough draft or
devlog notes into a post for the owner's own blog.[^description] The owner writes for developers
and gamers, many of them hostile to AI-written content, so a single invented detail or a flattened
"AI voice" costs credibility the owner cannot buy back.[^purpose] writing-blog-posts makes the agent
the owner's editor: the agent builds a ledger of everything the owner said, edits at the lightest
level that works, queries every gap, and traces each sentence back to the ledger before handing the
post back.[^workflow][^one-rule] Fiction belongs to [writing-manuscripts](writing-manuscripts.md),
and prose that is not the owner's own blog to [writing-prose](writing-prose.md).[^fiction][^prose]

## Scope

writing-blog-posts covers cleaning up, tightening, proofreading, lengthening or turning into a post
the owner's notes, bullet points, brain-dump, rough draft, devlog notes or existing post, and a
request for a post from a topic alone.[^description] writing-blog-posts' core rule is that every claim,
opinion, number, name and story in the finished post traces to the owner's material or to the
owner's answer to a question.[^one-rule] Game devlogs follow their own reference, which keeps every
failure, cut feature and open bug the owner recorded.[^devlogs]

## Neighboring work

writing-blog-posts edits the owner's own posts and leaves other writing to the skills below.[^description]

| Work | Owner |
|---|---|
| A writer's own fiction: a novel, a story or a chapter | [writing-manuscripts](writing-manuscripts.md)[^fiction] |
| Organization, brand or reported editorial pieces, and general prose a person reads | [writing-prose](writing-prose.md)[^description][^prose] |
| Posts for social platforms | [writing-social-content](writing-social-content.md)[^social] |
| UI copy, labels and interface text | [naming-software-terms](naming-software-terms.md)[^naming] |
| An independent review of a finished post | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-blog-posts reads the project's voice guide and post format before editing, and follows the project's scaffolding and draft marking. | [Workflow, step 1](../../skills/writing/writing-blog-posts/SKILL.md#workflow) | Not yet measured |
| R2 | Every claim, opinion, example, number, name and story in the post traces to the owner's material or to the owner's answer, and the trace check is shown in the report. | [Workflow, steps 2 and 6](../../skills/writing/writing-blog-posts/SKILL.md#workflow), [The one rule: add nothing the owner didn't give you](../../skills/writing/writing-blog-posts/SKILL.md#the-one-rule-add-nothing-the-owner-didnt-give-you) | [b01-cut-draft](../../bench/writing-blog-posts/cases/b01-cut-draft.md) result.3, [validation](../../bench/writing-blog-posts/validation.md) three-draft trace comparison |
| R3 | The owner's stance keeps its strength, with no hedging or certainty added. | [The one rule: add nothing the owner didn't give you](../../skills/writing/writing-blog-posts/SKILL.md#the-one-rule-add-nothing-the-owner-didnt-give-you) | [validation](../../bench/writing-blog-posts/validation.md) three-draft trace comparison |
| R4 | A cut removes whole sentences, clauses or phrases and keeps every surviving word exactly as the owner wrote it. | [The one rule: add nothing the owner didn't give you](../../skills/writing/writing-blog-posts/SKILL.md#the-one-rule-add-nothing-the-owner-didnt-give-you) | [b01-cut-draft](../../bench/writing-blog-posts/cases/b01-cut-draft.md) result.2 |
| R5 | The post keeps the owner's humor, asides, admissions and casual phrasing, uses no em dash unless the voice guide allows one, and carries none of the listed AI tells. | [The post has to sound like a person wrote it](../../skills/writing/writing-blog-posts/SKILL.md#the-post-has-to-sound-like-a-person-wrote-it), [ai-tells.md, AI tells to remove](../../skills/writing/writing-blog-posts/references/ai-tells.md#ai-tells-to-remove) | [b01-cut-draft](../../bench/writing-blog-posts/cases/b01-cut-draft.md) result.3 |
| R6 | Notes become paragraphs of joined points, not tidied bullets, and an opinion or story post gets no headings unless a reader navigates it. | [Notes should become prose, not tidied bullets](../../skills/writing/writing-blog-posts/SKILL.md#notes-should-become-prose-not-tidied-bullets) | Not yet measured |
| R7 | A gap the post cannot stand without becomes a visible `[TK: …]` marker with a numbered question in the report, a topic-only request gets questions instead of a draft, and a request to make a post longer gets questions instead of invented material. | [When something is missing: query, don't fill](../../skills/writing/writing-blog-posts/SKILL.md#when-something-is-missing-query-dont-fill) | [validation](../../bench/writing-blog-posts/validation.md) "make it longer, add stats" draft |
| R8 | A claim that looks wrong is flagged in the report with its source rather than silently fixed, and a link is suggested only after the agent opened it and only to a published post. | [Workflow, step 5](../../skills/writing/writing-blog-posts/SKILL.md#workflow) | Not yet measured |
| R9 | The editor's report opens on what held the draft back, lists changes by impact, and gives no reason that only sounds meaningful. | [The editor's report](../../skills/writing/writing-blog-posts/SKILL.md#the-editors-report) | [b01-cut-draft](../../bench/writing-blog-posts/cases/b01-cut-draft.md) result.4 |
| R10 | The post is saved as a draft where the project keeps posts, the owner's title is kept, and a published post's slug, title or metadata never changes without the owner's approval. | [Workflow, step 7](../../skills/writing/writing-blog-posts/SKILL.md#workflow), [Titles and descriptions](../../skills/writing/writing-blog-posts/SKILL.md#titles-and-descriptions) | Not yet measured |
| R11 | A devlog keeps every failure, cut feature and open bug, keeps numbers exact, and names no engine, tool or game the notes did not name. | [devlogs.md, Editing a devlog](../../skills/writing/writing-blog-posts/references/devlogs.md#editing-a-devlog) | [validation](../../bench/writing-blog-posts/validation.md) raw devlog notes draft |
| R12 | writing-blog-posts loads when the owner hands over their own notes or draft for their own blog, or asks for a post from a topic, and stays out of organization, brand or reported pieces, UI copy, code documentation, READMEs and commit messages. | [SKILL.md description](../../skills/writing/writing-blog-posts/SKILL.md) | Not yet measured |

## Protected requirements

writing-blog-posts protects four requirements: guards against inventing what the owner did not say,
and a guard against breaking the owner's published links.

- **R2, nothing added.** The opening gives the reason: an honest gap is always better than a
  plausible fabrication, and one invented detail costs credibility the owner cannot buy back.
- **R7, queries instead of filling.** The section on what is missing gives the reason:
  professional editors ask the author rather than fill a gap.
- **R8, links only after opening them.** Workflow step 5 gives the reason: a URL from memory is a
  guess, and a guess handed to the owner as a source is the same kind of invention the skill exists
  to prevent.
- **R10, a published slug kept.** The titles section gives the reason: a changed slug breaks every
  link to the post.

## Benchmark history

writing-blog-posts' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-blog-posts); the newest, 2026-11-28.json from
2026-11-28, compared the skill with no skill on one cut draft: with the skill against without, both
runs kept every surviving word in order against 92 percent, reworded 0 words against 11 and 12, and
kept the owner's "lol" in 2 of 2 runs against 0 of 2.[^result]

## Known gaps

writing-blog-posts has one benchmark case: the run comparing the cut rule with no skill,
2026-11-28.json, ran only b01-cut-draft, twice per arm on Claude, scored by an in-order word match
rather than a rubric judge, and found both arms reaching two thirds of the length and keeping every
number.[^result] The validation record compares the skill with no skill on three drafts by tracing
every claim, and names no date, agent, case ID or rubric.[^validation] R3 rests on one undated
sentence in the validation record, with no case or rubric item.[^validation] The validation
record's three-draft comparison traces invented claims only, so R7's TK markers and questions and
R11's kept failures, cut features and open bugs are untested.[^validation] R1, R6, R8, R10 and R12 are not yet measured, and no routing case
exists for the skill. b01-cut-draft result.3 grades kept numbers and the owner's voice only, so R5's
em-dash rule and AI tells and R2's trace check shown in the report are untested.

[^description]: [SKILL.md, description](../../skills/writing/writing-blog-posts/SKILL.md) loads the
    skill when the owner hands over their own notes, draft or devlog notes for their own blog, or
    asks for a post from a topic, and declines organization, brand or reported pieces, UI copy, code
    documentation, READMEs and commit messages.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-blog-posts/SKILL.md#writing-blog-posts)
    makes the agent the owner's editor and says readers hostile to AI-written content punish one
    invented detail or a flattened voice.
[^workflow]: [SKILL.md, Workflow](../../skills/writing/writing-blog-posts/SKILL.md#workflow) reads the
    voice guide, builds a source ledger, picks the lightest edit level, checks the owner's facts,
    traces every claim, and saves the post as a draft with a report.
[^one-rule]: [SKILL.md, The one rule](../../skills/writing/writing-blog-posts/SKILL.md#the-one-rule-add-nothing-the-owner-didnt-give-you)
    requires every claim, opinion, number, name and story to trace to the owner's material or answer.
[^devlogs]: [devlogs.md](../../skills/writing/writing-blog-posts/references/devlogs.md#editing-a-devlog)
    keeps every failure, cut feature and open bug in a devlog, and keeps numbers exact.
[^fiction]: [writing-manuscripts' SKILL.md](../../skills/writing/writing-manuscripts/SKILL.md) loads
    for a writer's own fiction and declines blog posts.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, from docs and reports to emails and announcements.
[^social]: [writing-social-content's SKILL.md](../../skills/writing/writing-social-content/SKILL.md)
    loads for organic social-media copy and declines long-form editorial.
[^naming]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for interface text such as labels, buttons, error messages and empty states.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, blog posts included, and declines writing it.
[^validation]: [validation.md](../../bench/writing-blog-posts/validation.md) compares the skill with
    no skill on a brain-dump, raw devlog notes and a "make it longer, add stats" request, and records
    5 to 19 invented claims per post and a shifted stance without the skill, and none with it.
[^result]: [2026-11-28.json](../../bench/results/writing-blog-posts/2026-11-28.json) records, under
    `agents.claude`, b01-cut-draft's in-order kept-word share at 1.0 with the skill against 0.919 and
    0.925 without, reworded words at 0 against 12 and 11, and the owner's "lol" kept in 2 of 2 runs
    against 0 of 2; under `method`, difflib word matching; and under `notes`, both arms reaching two
    thirds and keeping every number.
