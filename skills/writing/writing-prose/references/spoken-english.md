# Spoken English

Text reads like a person when each sentence is one an American would say to a colleague across a
desk. Model text fails this in small ways that add up: a word dropped to save space, a tense that
claims a habit where the writer meant an ability, "do not" where anyone would say "don't". None of
them is wrong enough to stop a reader, so nobody fixes them, and the whole page reads as a spec.
Read this before writing short forms (tickets, bullets, roadmaps, release notes, interface text)
and whenever a draft reads stiff but passes every other check.

## Keep the small words

Articles, helping verbs, "that", "of" and "to" carry how the words relate. Strip them and the
reader rebuilds the sentence. This holds in bullets, ticket lines and notes as much as in a
paragraph: a short line is still a sentence.

| Stripped | As a person says it |
|---|---|
| Access denied. | Access is denied. / You don't have access. |
| Report emailed to partner on first of month. | Each partner gets the report by email on the first of the month. |
| Select file, then click Upload. | Select the file, then click Upload. |
| Rules defined in admin app apply immediately. | The rules you set in the admin app apply right away. |

A heading, a button or a field label can be a fragment, because it names something rather than
saying something about it. A line that makes a claim or gives an instruction is a full sentence.

## Choose the tense that says what you mean

The bare present claims that something already happens, as a habit or a fact. Use it only for that.

| Meaning | Form | Example |
|---|---|---|
| Something is true now, or always happens | bare present | "The export runs every night." |
| Someone is able or allowed to do something | can | "Operations can change a routing rule without a release." |
| Something will happen, or a plan says it will | will | "Once this ships, partners will get their report on the first." |
| Someone will be able to do something | will be able to | "You'll be able to pause a provider in one click." |

"Operations changes routing in minutes" says operations does this routinely, which is not what the
writer meant. A roadmap, milestone, plan or proposal describes what has not happened yet, so it
takes "will" and "can"; a ticket's Done when line is a check someone runs once the work is done,
so it can stay in the present: "Every order from last year is in the warehouse."

Cut "you can" in front of an instruction, where it only adds words: "Store your files online", not
"You can store your files online". Keep "can" where the sentence states an ability.

## Use contractions

Americans say "it's", "don't", "isn't", "you're", "you'll", "we'll", "can't" and "won't", and text
without them reads as a form letter. A contraction also keeps the "not" from being missed:
"isn't" is harder to skim past than "is not". Skip the awkward ones ("there'd", "it'll", "should've")
and a noun with a verb glued on ("the server's restarting"). A project's own style wins where it
says otherwise.

## Prefer the everyday word

| Stiff | Everyday |
|---|---|
| utilize, leverage | use |
| obtain, procure | get |
| commence, initiate | start |
| facilitate | help |
| in order to | to |
| prior to | before |
| is able to | can |
| at this point in time | now |
| configure the setting | set up, turn on, change |

A verb with a particle ("set up", "find out", "turn off", "sign in") is how Americans talk, and it
is usually shorter and clearer than its formal twin.

## Untangle noun strings

More than two nouns stacked in front of a noun make the reader work out how they relate. Add the
prepositions and articles that say it.

| Stacked | Untangled |
|---|---|
| partner outcome file import error handling | how errors are handled when a partner's outcome file is imported |
| lead routing rule change approval | approval for a change to a lead's routing rule |

## Let sentences hand off

- **Keep the subject next to its verb.** A reader holds the subject until the verb arrives; a long
  clause between them is where they lose the thread. "The team, after three weeks of testing on
  staging with real traffic, decided" becomes "After three weeks of testing on staging with real
  traffic, the team decided".
- **Keep one topic running through a paragraph's openings.** When each sentence opens on the same
  thing, or on something the last one ended with, the paragraph reads as one thought.
- **One point per sentence's end.** Put the new information last. Two short sentences that make
  one point read better joined with "and", "so" or a semicolon.

## Give a list one shape

Every bullet in a list has the same grammatical shape: all full sentences, or all fragments that
finish the lead-in. A list that switches between "You'll see why each lead went where it did" and
"Provider pause in one click" reads as two writers. Full-sentence bullets end with a period.

## Read it aloud

Say each sentence, bullet and line as you would to a colleague. Wherever you would add a word to
say it, add it; wherever you stumble, stop for breath twice or hear a form letter, rewrite it.
Reading aloud catches the dropped word that reading silently skips, because the eye fills it in and
the voice can't.

## A passage, before and after

Stiff, every line a spec:

> **Objective:** Operations changes routing rules in admin app without release. Opted-out persons
> not texted. Lead record owned by platform, single source of truth.

As a person says it:

> **Objective:** Every new lead will live in one record the company owns, and operations will be
> able to change which provider follows up with each lead in minutes, instead of waiting for a
> release. The system will check each lead's consent and the opt-out list before a text message is
> sent.

What changed: "will" for a milestone that hasn't happened yet, the small words back in, "single
source of truth" said as what it means, and the opt-out line says what the system will check
instead of promising that nobody will ever get a text.
