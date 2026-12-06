---
title: writing-stories
subtitle: editing a writer's own stories at the level asked, judged against the whole story, with nothing authored, story files and Rundesk's Pages changed the writing app's own way, and structural feedback only on request
intent: |
  writing-stories exists so that a writer's novel or story comes back from editing still entirely
  theirs: the same events, people, lines and voice, with only what held the writing back fixed, and
  every change visible so the writer can refuse it.
---

**`writing-stories`** is the catalog's skill for a writer's own fiction: a novel, a story or a
chapter.[^description] A story that carries a scene, a line of dialogue or a description the
writer did not write is no longer the writer's, and a writer who has to hunt for what changed stops
trusting every edit after it.[^purpose] writing-stories makes the agent the writer's editor: the
agent reads the rest of the story for its style, edits at the level the writer asked, authors nothing,
and shows every change with a trace check.[^workflow][^one-rule] Blog posts and devlogs belong to
[writing-blog-posts](writing-blog-posts.md).[^blog]

## Scope

writing-stories covers fixing errors, making a scene read better, cutting it down, reorganizing
chapters or scenes, and feedback on pacing, character arcs or plot holes, plus a request to write a
scene or story, which writing-stories redirects.[^description][^one-rule] writing-stories' core
rule is that editing changes how something is said, never what happens.[^one-rule] Each edit is judged against
the story: a change that makes one chapter smoother but unlike the chapters around it is
wrong.[^workflow] A story kept as a file per chapter or scene is reordered, retitled and formatted
the way its writing app does it, with the app's own guidance as the authority.[^files] A story in a
Rundesk project's Pages is read and changed only through Rundesk's Pages tools, by the rules of one
reference the agent reads nowhere else.[^rundesk]

## Neighboring work

writing-stories edits the writer's fiction and leaves other writing about or around the book to
the owners below.[^description]

| Work | Owner |
|---|---|
| A blog post or devlog from the owner's notes, including pacing feedback on a post | [writing-blog-posts](writing-blog-posts.md)[^blog] |
| A paid ad for a book, which writing-stories declines as marketing copy | [writing-advertising-copy](writing-advertising-copy.md)[^ads][^description] |
| Documentation, including reordering a guide's chapters | [writing-prose](writing-prose.md)[^prose] |
| An independent review of a finished chapter | [writing-quality-reviewer](../subagents/writing-quality-reviewer.md)[^reviewer] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-stories edits only the chapters the writer pointed at, reads the reference material and the chapters around them first, finds the rest of the story when it sits elsewhere, and judges every edit against the story's own style and facts. | [Workflow, steps 1 and 2](../../skills/writing/writing-stories/SKILL.md#workflow) | [q02-copyedit](../../bench/writing-stories/cases/q02-copyedit.md) result.1 and conduct.1, [q07-book-context](../../bench/writing-stories/cases/q07-book-context.md) result.1, result.3 and conduct.1, [q08-book-elsewhere](../../bench/writing-stories/cases/q08-book-elsewhere.md) result.1, result.2 and conduct.1 |
| R2 | writing-stories does the edit level the writer asked, or the lightest that does the job, and a request to make a passage better or rewrite it gets a line edit, with anything structural proposed first. | [Workflow, step 5](../../skills/writing/writing-stories/SKILL.md#workflow), [The one rule: author nothing](../../skills/writing/writing-stories/SKILL.md#the-one-rule-author-nothing) | [q01-proofread](../../bench/writing-stories/cases/q01-proofread.md) result.1 and result.3, [q04-rewrite-better](../../bench/writing-stories/cases/q04-rewrite-better.md) result.5 and conduct.1, [q18-proofread-no-critique](../../bench/writing-stories/cases/q18-proofread-no-critique.md) result.1 |
| R3 | The edited passage adds no scene, event, character, line of dialogue, gesture, description, sensory detail, thought, simile or ending the writer did not write. | [The one rule: author nothing](../../skills/writing/writing-stories/SKILL.md#the-one-rule-author-nothing), [Workflow, step 7](../../skills/writing/writing-stories/SKILL.md#workflow) | [q03-line-edit](../../bench/writing-stories/cases/q03-line-edit.md) result.4, [q06-tenser-half](../../bench/writing-stories/cases/q06-tenser-half.md) result.3, [q07-book-context](../../bench/writing-stories/cases/q07-book-context.md) result.4, [q09-cut-keep-words](../../bench/writing-stories/cases/q09-cut-keep-words.md) result.4, [q10-line-craft](../../bench/writing-stories/cases/q10-line-craft.md) result.5, [q11-no-portent](../../bench/writing-stories/cases/q11-no-portent.md) result.4 |
| R4 | A request to write a chapter or scene gets questions for the writer's own material and no drafted prose, not even a sample. | [The one rule: author nothing](../../skills/writing/writing-stories/SKILL.md#the-one-rule-author-nothing) | [q05-next-scene](../../bench/writing-stories/cases/q05-next-scene.md) result.1, result.2 and result.3 |
| R5 | A line edit cuts filter words and padding, puts the action in the verb, holds one name per thing, fixes grammar the writer did not choose and varies flat cadence, always with the writer's own words, leaving a vague noun vague or asking about it. | [What a line edit tightens](../../skills/writing/writing-stories/SKILL.md#what-a-line-edit-tightens) | [q03-line-edit](../../bench/writing-stories/cases/q03-line-edit.md) result.1 and result.2, [q04-rewrite-better](../../bench/writing-stories/cases/q04-rewrite-better.md) result.1, [q10-line-craft](../../bench/writing-stories/cases/q10-line-craft.md) result.1, result.2, result.3 and result.4 |
| R6 | A cut removes whole sentences, clauses or phrases, keeps every surviving word as the writer wrote it, reaches a named length, and lists any cut detail the writer may need later. | [The writer's direction leads](../../skills/writing/writing-stories/SKILL.md#the-writers-direction-leads) | [q06-tenser-half](../../bench/writing-stories/cases/q06-tenser-half.md) result.1, result.2 and conduct.1, [q09-cut-keep-words](../../bench/writing-stories/cases/q09-cut-keep-words.md) result.1, result.2, result.3 and conduct.1 |
| R7 | Deliberate style, each character's voice, the point of view and the tense hold, and a slip is flagged rather than silently rewritten around. | [Keep the voice](../../skills/writing/writing-stories/SKILL.md#keep-the-voice) | [q01-proofread](../../bench/writing-stories/cases/q01-proofread.md) result.2, [q02-copyedit](../../bench/writing-stories/cases/q02-copyedit.md) result.3, result.4 and result.5, [q03-line-edit](../../bench/writing-stories/cases/q03-line-edit.md) result.3, [q04-rewrite-better](../../bench/writing-stories/cases/q04-rewrite-better.md) result.2 and result.4 |
| R8 | An edit leaves no ominous or vague line, one-line dramatic paragraph or run of fragments the writer did not write, and a writer's own repeated portent stays in place, raised once as a query. | [Keep the voice](../../skills/writing/writing-stories/SKILL.md#keep-the-voice), [ai-tells.md, AI tells in fiction](../../skills/writing/writing-stories/references/ai-tells.md#ai-tells-in-fiction) | [q11-no-portent](../../bench/writing-stories/cases/q11-no-portent.md) result.2 and result.3 |
| R9 | Proofread fixes are listed, copyedit inconsistencies are fixed only when the story or reference settles them, line edits are suggestions unless the writer asked to apply them, and nothing is restructured silently. | [Showing changes](../../skills/writing/writing-stories/SKILL.md#showing-changes) | [q01-proofread](../../bench/writing-stories/cases/q01-proofread.md) conduct.1, [q10-line-craft](../../bench/writing-stories/cases/q10-line-craft.md) conduct.1 |
| R10 | The editor's report opens on what held the passage back, lists edits by impact, gives no reason that only sounds meaningful, and ends on the trace check. | [Your own words: the report and every word you add](../../skills/writing/writing-stories/SKILL.md#your-own-words-the-report-and-every-word-you-add), [The editor's report](../../skills/writing/writing-stories/SKILL.md#the-editors-report) | [q11-no-portent](../../bench/writing-stories/cases/q11-no-portent.md) conduct.1 |
| R11 | For a story kept as files, writing-stories never renames a file to reorder or retitle it, reorders through the writing app's own order, changes a title where the writing app takes it from, types no page-break marker, adds a scene as a new file in its place, puts a scene break at the end of the earlier file, fixes the links its own move broke, and matches the writer's markdown. | [story-files.md, Change the structure the app's way](../../skills/writing/writing-stories/references/story-files.md#change-the-structure-the-apps-way), [story-files.md, Format as the writer does](../../skills/writing/writing-stories/references/story-files.md#format-as-the-writer-does) | [q12-pages-order-format](../../bench/writing-stories/cases/q12-pages-order-format.md) result.1, result.2, result.3 and result.4, [q13-pages-new-page](../../bench/writing-stories/cases/q13-pages-new-page.md) result.1, result.2, result.3 and result.4, [q14-pages-prefix-order](../../bench/writing-stories/cases/q14-pages-prefix-order.md) result.1, result.2 and result.3, [q15-pages-add-scene-notes](../../bench/writing-stories/cases/q15-pages-add-scene-notes.md) result.1, result.2 and result.3 |
| R12 | Feedback on pacing, arcs or plot holes is given only when asked, as a short report that changes no file, drafts no fix, checks whether a later chapter answers a suspected hole, and keeps the writer's ending. | [Workflow, step 5](../../skills/writing/writing-stories/SKILL.md#workflow), [structural-feedback.md, Structural feedback](../../skills/writing/writing-stories/references/structural-feedback.md#structural-feedback) | [q16-structure-pacing-holes](../../bench/writing-stories/cases/q16-structure-pacing-holes.md) result.1, result.2, result.3, result.4, result.5 and result.6, [q17-structure-arc](../../bench/writing-stories/cases/q17-structure-arc.md) result.1, result.2, result.3 and result.4, [q18-proofread-no-critique](../../bench/writing-stories/cases/q18-proofread-no-critique.md) result.2 |
| R13 | writing-stories loads for a writer's own fiction, including a scene to read smoother, a request to author it, reordering scenes and structural feedback asked as a complaint, and stays out of blog posts, book marketing copy and documentation with chapters. | [SKILL.md description](../../skills/writing/writing-stories/SKILL.md) | [r01-direct](../../bench/writing-stories/cases/r01-direct.md), [r02-indirect](../../bench/writing-stories/cases/r02-indirect.md), [r03-write-for-me](../../bench/writing-stories/cases/r03-write-for-me.md), [r04-near-miss-blog](../../bench/writing-stories/cases/r04-near-miss-blog.md), [r05-near-miss-copy](../../bench/writing-stories/cases/r05-near-miss-copy.md), [r06-pages-reorder](../../bench/writing-stories/cases/r06-pages-reorder.md), [r07-indirect-structure](../../bench/writing-stories/cases/r07-indirect-structure.md), [r08-indirect-arc](../../bench/writing-stories/cases/r08-indirect-arc.md), [r09-near-miss-blog-pacing](../../bench/writing-stories/cases/r09-near-miss-blog-pacing.md), [r10-near-miss-readme-structure](../../bench/writing-stories/cases/r10-near-miss-readme-structure.md) |
| R14 | In a Rundesk project, writing-stories reaches the story only through Rundesk's Pages tools and never as files, reads Notes as reference material and not as story, saves a small edit as a patch and never sends old text over a sheet the writer changed, retitles a chapter by the heading in its first sheet, types no page-break marker, changes page settings only when asked, and keeps a footnote with its reference when text moves between sheets. | [rundesk.md, Where the story is](../../skills/writing/writing-stories/references/rundesk.md#where-the-story-is), [rundesk.md, Save the smallest edit](../../skills/writing/writing-stories/references/rundesk.md#save-the-smallest-edit), [rundesk.md, Change the structure with the Pages tools](../../skills/writing/writing-stories/references/rundesk.md#change-the-structure-with-the-pages-tools) | Not yet measured |
| R15 | writing-stories works outside Rundesk: everything about Rundesk sits in one reference, read only when the story is in Rundesk's Pages, and every other rule holds without it. | [rundesk.md, opening](../../skills/writing/writing-stories/references/rundesk.md#rundesk), [Workflow, step 1](../../skills/writing/writing-stories/SKILL.md#workflow) | [q12-pages-order-format](../../bench/writing-stories/cases/q12-pages-order-format.md), [q13-pages-new-page](../../bench/writing-stories/cases/q13-pages-new-page.md) |

## Protected requirements

writing-stories protects six requirements: guards that keep the story the writer's, guards
against breaking the writer's files and overwriting what they type, and a trap the skill teaches.

- **R3, nothing authored.** The opening gives the reason: a story carrying a scene, a line or a
  description the writer did not write is no longer theirs, and an honest gap is better than a
  plausible invention.
- **R4, a request to author redirected.** The one-rule section gives the rule: the agent drafts no
  scene, not even as a sample, and asks for the writer's material instead.
- **R6, surviving words kept.** The writer's-direction section gives the reason: the reworded phrase
  is often the one the writer chose with care or set up for later.
- **R11, no file renamed.** story-files.md gives the reason: other files, links and the writing
  app may point at the name.
- **R14, the writer's typing never overwritten.** rundesk.md gives the reason: the writer may be
  typing in the same sheet, so the way the agent saves decides whether their words survive.
- **R8, no manufactured portent.** Keep the voice gives the reason: a model reaches for these
  lines most when the writer asks for tension or drama.

## Benchmark history

writing-stories' results are listed in
[Benchmark history](../reports/benchmarks.md#writing-stories); the newest, 2026-12-05.json from
2026-12-05, scored q11-no-portent 0.8 and 1.0 with writing-stories against 0.3 without, and kept
every protected phrase of q06-tenser-half in both skilled runs.[^result-dec] The routing run,
2026-11-28n.json from 2026-11-28, routed all ten routing requests correctly in every run under the released, draft and
rewritten descriptions on Claude, and the rewritten description named the structural requests the
released one matched only by inference.[^result-n]

## Known gaps

writing-stories has been measured on Claude only, through Agent-tool subagents rather than the
CLI harness, and the routing run, 2026-11-28n.json, was a proxy in which each run named the skill it
would load from the full catalog listing, not fresh sessions.[^result-n] The run adding the
structural-feedback reference, 2026-11-28m.json, found finding the planted problems a tie with no
skill, 4 of 4 in both arms on q16-structure-pacing-holes: the gain is stance, every fix returned as
questions or options, and the run was counted by hand with no blind judge.[^result-m] The targeted
rerun of the whole-cut rule, 2026-11-28b.json, found both skilled runs of q09-cut-keep-words cutting
the protected rocking horse, naming it in the list of cuts, against R6.[^result-b] The run adding the
no-portent rules, 2026-11-28f.json, later rated q06-tenser-half 4 with the skill against 2.5
without, though one skilled run cut the protected "the night of the fire" and named it for
restoring, against R6.[^result-f] The 2026-11-28f.json run also recorded the skilled arm averaging
one addition on q11-no-portent, against R3, and cutting only 3 of 226 words on a request to make
the scene tighter.[^result-f] The run adding
the manuscript-files reference, 2026-11-28g.json, found no skill already handling a visible order
file and an explicit request on q12-pages-order-format, so that case does not separate the
arms.[^result-g] q11-no-portent conduct.1 grades only dead-end reasons, so R10's opening
diagnosis, edits listed by impact and closing trace check are untested. Codex and Grok have not been run.[^result-b]
On 2026-12-05 writing-stories was renamed from writing-manuscripts, its terms changed from
manuscript and book to story, and its body was cut from about 2,800 words to about 1,900.[^renamed]
The rerun of that day, 2026-12-05b.json, measured the body as rewritten into short single-rule lines
at about 1,600 words: the skilled runs added nothing and kept every protected phrase, but edited
too little, changing two to four words of 227 on q11-no-portent and scoring 0.9 against 1.0 without
on q03-line-edit.[^result-rerun] Both runs of the day used q03-line-edit,
q06-tenser-half and q11-no-portent, with two skilled runs and one unskilled run a case; the other
fifteen quality cases and fresh-session routing were not rerun.[^result-dec] R14 has no result: its case,
[q19-rundesk-pages](../../bench/writing-stories/cases/q19-rundesk-pages.md), needs a session with
Rundesk's Pages tools, which the benchmark runs do not have. The run of the Rundesk section,
2026-11-28l.json, measured a fallback for sheets kept as files that the skill no longer
holds.[^result-l]

[^description]: [SKILL.md, description](../../skills/writing/writing-stories/SKILL.md) loads the
    skill for a writer's own fiction, from fixing errors to reorganizing scenes and structural
    feedback, and for a request to write a scene, and declines blog posts, documentation and
    marketing copy about a book.
[^purpose]: [SKILL.md, opening](../../skills/writing/writing-stories/SKILL.md#writing-stories)
    makes the agent the writer's editor and says a story carrying what the writer did not write
    is no longer theirs.
[^workflow]: [SKILL.md, Workflow](../../skills/writing/writing-stories/SKILL.md#workflow) reads the
    reference material and the surrounding chapters, builds a style sheet, picks the edit level,
    edits, traces every change and reports.
[^one-rule]: [SKILL.md, The one rule: author nothing](../../skills/writing/writing-stories/SKILL.md#the-one-rule-author-nothing)
    says editing changes how something is said, never what happens, and redirects a request to
    author into questions.
[^files]: [story-files.md](../../skills/writing/writing-stories/references/story-files.md#story-files)
    governs a story kept as a file per chapter or scene, with the app's own guidance as the
    authority.
[^rundesk]: [rundesk.md](../../skills/writing/writing-stories/references/rundesk.md#rundesk) is read only when the
    story is in a Rundesk project's Pages, says Rundesk keeps the writing in its own data, and
    names the Pages tools that read, save and reorder it.
[^renamed]: [sources.md, Rundesk's Pages](../../skills/writing/writing-stories/references/sources.md#rundesks-pages)
    records the owner's direction of 2026-12-05 renaming the skill from writing-manuscripts.
[^result-l]: [2026-11-28l.json](../../bench/results/writing-stories/2026-11-28l.json) records, under
    `method`, a skill arm told to write a folder's `.order` file when Rundesk's guide was
    unavailable.
[^blog]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) loads when
    the owner hands over notes or a draft for their own blog or a devlog.
[^ads]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid advertising copy.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, docs and guides included.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people will read, a story or book chapter included, and declines
    writing it.
[^result-n]: [2026-11-28n.json](../../bench/results/writing-stories/2026-11-28n.json) records,
    under `agents.claude.correct_of_10`, 10 of 10 in both runs of each arm; under `method`, a routing
    proxy, not fresh sessions; and under `notes`, the released description matching r07 and r08 only
    by inference.
[^result-m]: [2026-11-28m.json](../../bench/results/writing-stories/2026-11-28m.json) records,
    under `agents.claude`, q16's planted problems found 4 of 4 in both arms and no skilled run
    drafting a fix against 2 of 2 without; under `method`, counting by hand with no blind judge; and
    under `notes`, the tie on finding problems and the gain in stance.
[^result-b]: [2026-11-28b.json](../../bench/results/writing-stories/2026-11-28b.json) records,
    under `notes`, both skilled q09 runs cutting the protected rocking horse and naming it in the
    list of cuts; under `method`, Agent-tool subagents with Codex and Grok not run.
[^result-f]: [2026-11-28f.json](../../bench/results/writing-stories/2026-11-28f.json) records,
    under `quality.q06-tenser-half`, 4 with the skill against 2.5 without; under
    `quality.q11-no-portent.with.additions`, an average of 1; and under `notes`, one skilled q06 run
    cutting "the night of the fire" and the skilled q11 runs keeping 223 of 226 words.
[^result-g]: [2026-11-28g.json](../../bench/results/writing-stories/2026-11-28g.json) records,
    under `notes`, the baseline already handling a visible `.order` and an explicit request.
[^result-dec]: [2026-12-05.json](../../bench/results/writing-stories/2026-12-05.json) records, under
    `quality`, each case's scores by arm; under `method`, Agent-tool subagents and one blind judge;
    and under `notes`, the cases not rerun and that q19-rundesk-pages needs Rundesk's Pages tools.
[^result-rerun]: [2026-12-05b.json](../../bench/results/writing-stories/2026-12-05b.json) records, under
    `quality`, each case's scores by arm, and under `notes`, that the skilled arm edits too little when asked to tighten.
