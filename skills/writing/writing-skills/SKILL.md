---
name: writing-skills
description: Use when creating, editing, tightening, reviewing, splitting or testing a skill, including a description that fires at the wrong time or never fires. It supplies the authoring contract, the routing rules that decide whether a skill loads at all, and the comparison that proves it earns its context. Do not use it to carry out an existing skill's workflow, or for one-off automation that belongs in the project it serves.
---

# Writing skills

A skill is instructions an agent loads when it recognizes the work. Two things decide whether it
earns its keep: whether it **fires at the right moment**, and whether the agent that loads it then
does **better work than it would have unaided**. Every rule below serves one of those two.

## Extend before you create

1. Read the skills that already exist. Match the new capability against each description, then
   read the bodies of the close ones.
2. **Extend the owner** when the capability shares its trigger, workflow and judgment: add a
   section, a reference or a script there. A neighbor skill splits the routing in two, and an
   agent loads one half.
3. **Create a skill** only for a different trigger. Write down what the difference is.

**Never copy a skill under a new name to change part of it.** The copies drift and nothing compares
them again. Work that needs different wording for one stack gets a **variant**: an overlay with
only the files that differ.

## Choose the artifact

- A **skill** holds when to act, the judgment to apply, the procedure and how to prove the result.
- A **reference** holds detail, read only when the work reaches it.
- A **script** holds deterministic work, done identically every time.

**Look for the script while you write.** Wherever a rule turns on a fact, a count or a limit an
agent would otherwise work out by hand, offer a very small, tested, deterministic script that does
that one thing: the word count of release notes against a budget, whether frontmatter parses.

- Everyone who has the skill gets the same answer from the same code.
- Propose it to the person before adding it: a script runs on every machine the skill reaches.
- Read [Workflow scripts](references/workflow-scripts.md) before shipping one.
- One-off automation stays in the project it serves.

## Shape

```text
<name>/
├── SKILL.md required: routing and the core procedure
├── references/ optional: detail loaded only when needed
├── scripts/ optional: deterministic commands
├── assets/ optional: templates and output material
└── variants/ optional: overlays carrying only the files that differ
```

Create a directory only when it has content. No README, no changelog, no record of how the skill
came to be: the history lives in version control.

## Name the work

- Follow the catalog's naming convention when it has one, such as one prefix per group.
- Otherwise name a skill `<verb>-<object>`: `using-haskell`, `designing-onboarding`.
- Pick the verb whose meaning fits. Add one to this table only when none fits, in the same change.

| Verb | Work named |
|---|---|
| `using-` | working in one technology: a language, framework, engine, data store or tool |
| `directing-` | steering a generative model's output take by take toward a brief |
| `designing-` | deciding what something should be, before or while it is built |
| `engineering-` | a technical concern that cuts across the code |
| `writing-` | producing text for people or for agents |
| `naming-` | choosing the terms a system uses |
| `researching-` | gathering outside evidence on a subject |
| `reviewing-` | judging finished work |
| `testing-` | proving behaviour with automated checks |
| `debugging-` | finding the cause of a failure |
| `managing-` | coordinating work or a hosted workflow |

## Write the description first

Frontmatter carries `name` and `description`, nothing else. The description is the whole trigger:
the only part in context before the skill fires, and paid for on every turn.

- Match `name` to the directory: lowercase letters, digits and single hyphens.
- Start with `Use when`, and route on **what the person wants**, including requests that never name
  the skill.
- Say what the skill supplies.
- Add `Do not use` only for a near-miss that would otherwise steal the trigger.
- Name a tool or file type only where it decides whether the skill should fire.
- Leave out steps, tests, benefits and implementation detail.
- **Keep it under about 60 words.** Name the kind of work once: "an edit of a writer's own story"
  already routes a proofread, a cut and a tightened scene. Add an instance only when a trigger test
  shows a real request missing without it.
- **Lean toward firing.** A skill that never loads costs the whole task and nothing reports it. One
  that loads and proves unneeded costs one read.

```yaml
# Bad: implementation and verification, none of which can route.
description: Use when creating release notes. It reads Git history, writes Markdown, groups
 commits, checks links, runs validation, and produces internal and public versions.

# Good: intent, the judgment supplied, and the nearest boundary.
description: Use when preparing release notes from shipped repository changes. It supplies an
 audience-focused workflow grounded in verified history. Do not use for unreleased plans.
```

Read [Descriptions](references/descriptions.md) before writing or repairing one.

## Write for an agent that can already think

The agent reads the skill mid-task, looking for what to do next.

**Write a path, not a pile.** The usual failure is a text dump: every rule that came up, at full
length, several of them twice.

- Order the body as the work runs, so each step hands over to the next.
- Open with a short paragraph that says what the skill is for and why it exists. After that,
  write short sentences in lists: a paragraph in the middle hides the step the agent is looking
  for. Keep a paragraph only where an idea needs its sentences together.
- State a rule once, where the agent meets it. A rule in three sections reads as three rules.
- Give a rule one sentence and its reason another. An example earns its lines only where the rule
  is misread without it.
- Draft, then cut: delete each sentence in turn, and leave it out when the agent would do the same
  without it. Most skills fit in 1,500 words of prose, tables and code aside.

**Write each rule so it is followed.**

- Use imperative steps. Assume the reader reasons well and uses ordinary tools.
- **Instruct the reader; never describe agents.** Turn what you saw agents or models do into the
  instruction it calls for, with the reason as a fact about the work: "Search the shipped docs for
  each name: the PHP name does not compile", not "Models write framework code from PHP names". The
  reader can act on an instruction but not on commentary; the observation goes in the sources.
- **Explain why a rule exists.** An agent given the reason applies the rule to the case you did not
  foresee. Capitals are usually a sentence missing its reason.
- Open each step with what the agent will see or decide.
- Make the agent or the acting thing the subject: "the installer reads frontmatter as YAML".
- Keep one term per thing. An agent reads a new word as a new concept.
- Cut lead-ins such as "It's important to" and "Make sure to".
- Teach a trap as symptom, cause, replacement, and the proof it is fixed.
- Give exact commands for fragile operations, and judgment where several approaches work.
- Name no machine path, repository or other skill. A skill is copied wherever the work happens.

**Keep `SKILL.md` to the core.**

- The core procedure, one strong default and the non-obvious traps stay in `SKILL.md`, under 500
  lines.
- Conditional detail moves to `references/`, each introduced by when to read it.
- Keep one source of truth and link to it. A fact written in two files drifts in one.
- Cut background, history, dated claims, and what the agent's other rules already say.

## Budget the context

| Part | Paid | Keep there |
|---|---|---|
| `description` | every turn | the shortest complete trigger |
| `SKILL.md` | when the skill fires | core procedure, defaults, traps |
| `references/` | when read | conditional detail, long examples |
| `scripts/` | output only | deterministic work, bounded output |
| `assets/` | when used | templates and output material |

A skill covering several stacks gets one reference per stack, so the agent reads only its own.

## Prove the skill works

A skill is done when it fires on the right work and improves the result, not when it reads well.

1. **Validate the shape:** the directory name, the matching `name`, a description that can route.
2. **Test the trigger** in fresh sessions: a direct request, an indirect one that never names the
   skill, and a near-miss that should not load it. Fix routing by category, never by pasting the
   failing phrase into the description.
3. **Compare against no skill.** Run the same realistic task with and without it, and read both
   results. Guidance that earns no visible improvement gets cut.
4. **Review the writing separately:** routing, order, duplication, length, references.

Read [Evaluating](references/evaluating.md) for how to run and record the comparison.

## Keep the skill current

An agent trusts a stale skill. When work proves a rule wrong, fix the skill in the same change, and
say in your reply what you changed.
