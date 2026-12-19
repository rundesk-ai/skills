---
name: writing-prose
description: Use before writing or editing any text a person will read, even one line, because model-written text reads as AI slop at any length — a tooltip, label, button, error message, empty state, setting description, code comment or docstring as much as a README, docs, release notes, roadmap, report, email, website or product copy, pull request or issue description, an explanation of how something works, or any reply longer than a few lines — alongside any skill that owns the form, and when text reads as generic, vague, padded or machine-written. It supplies the English layer that keeps out slop, text that builds to one point in the reader's words, names what it is about and sounds like a person wrote it. Do not use for code itself, such as logic, refactoring or fixing a failure.
---

# Writing prose

Readers of prose that links well but makes no point feel their time was wasted, even when they
cannot say why. The cause is usually the same: the sentences link to each other well (**cohesion**),
but the piece does not build to a point (**coherence**), and every sentence has the same rhythm
(**cadence**). The fixes come in that order of importance: **coherence, then cadence, then
cohesion.** A reader forgives a clumsy sentence around a clear point; polished sentences with no
point leave them cheated, and no amount of polish rescues that. Underneath all three is perspective,
from both ends: write from where the reader sits, in the reader's own words, and from what you
actually saw, about who does what.

These rules are the English layer for anything a person reads: a whole document, one line of
interface text, a code comment. When a skill or template owns the form (release notes, a docs page,
a ticket, a label's naming), its structure and terms win, and these rules decide how the words read.

Scrubbing the tics (the em dashes, "not X, but Y", "honestly?") does not fix this. Text with every
tic removed still reads as machine-made when it has no point, no chain and one rhythm, because those
live in the structure of the whole piece, not in any sentence.

**The three C's are required, not advice:** a piece that fails any one of them is not done, however
clean its sentences. Prose that sounds like a person is what passing all three produces: a point
the reader is led to, a rhythm that moves, and sentences that lean on each other. The stiff run of
"It does X. It does Y." fails two at once, cadence (one length and shape) and cohesion (facts
stacked with no so, because or then between them), and no edit may fix one C by worsening another.

## Before drafting

1. **Write the point in one sentence:** what the reader should believe or do by the end. If you
   cannot, you are not ready to draft. Work it out, or ask for it. When the requester gave you a
   thesis and their reasons, the piece argues that, not a safer consensus version. The point, the
   angle and the judgment are the requester's to supply: a point you generate from a bare topic
   drifts to the safe average. With only a topic, ask for the point; when you cannot ask, propose
   one and say plainly it is your proposal. Never write a balanced survey in its place. When you
   are explaining something you examined yourself (code you read, data you ran, a system you
   traced), what you found is the point, and stating it is your job; see
   [Explaining](references/explaining.md).
2. **Name the reader, what they already know, and what they will do with the text:** decide,
   approve, follow steps, look something up. That decides the form (see
   [Fit the form](#fit-the-form)) and which words need no explaining.
3. **List the claims that support the point, strongest first,** then order them as a chain in which
   each depends on the one before: because A, B; because B, C; so the point.
4. **Find where a skeptical reader stops agreeing,** and plan where the text answers them.
5. **Decide the ending, then the opening that sets it up,** or draft through to the conclusion and
   then rewrite the opening so it points there.

## Coherence: build a chain, not a list

The usual failure is a row of reasonable, parallel points, then a conclusion that is asserted
rather than earned. Any paragraph could move or go and nothing would break.

- **Every paragraph moves the reader toward the point.** A paragraph that is true and interesting
  but moves nobody comes out.
- **Rank the support.** Lead with the strongest reason or build to it on purpose; five reasons given
  equal weight read as no reason. Judge strength by this reader: the reason that touches what they
  are trying to do, or answers what they would object to, beats the one that sounds most general.
  When you cannot tell, ask the requester which reason carries the argument.
- **Shepherd the reader.** Notice where a reader would wander off the path or stop agreeing, and
  close that path where it opens: answer the objection, or raise an idea and reject it in the open.
  The strongest pieces make the objection part of the conclusion ("the debt work isn't a delay on
  their requests; it's the fastest route to them").
- **Keep every promise.** An analogy, question or setup in the opening pays off later. An ending
  that restates the opening is not a payoff; a callback works only if the middle earned it.
- **Don't argue in bullets.** A bullet list drops the "because" between claims, so the reader gets
  parallel assertions and has to build the chain themselves. Bullets are for things that really are
  parallel: steps, options, a checklist, items to compare.

## Perspective: write from the reader's side

The reader was not there while you worked. They don't know your file names, your ticket numbers,
the order you tried things in, or the label you coined an hour ago, and nothing in the text tells
you what they are missing, because to you it all reads as obvious.

- **Lead with what the reader gets, not what you did.** "Exports now finish in under a minute," then
  how, only if they need the how to trust or repeat it. A report that narrates the work in the order
  it happened ("First I looked at…, then I tried…") makes the reader dig for the result.
- **Hold one point of view.** Where the text is written to the reader, call them "you" and the
  writer "I" or "we", and keep it. Never call the reader "the user" in text they read, and don't
  drift between "we", "the team" and "one".
- **Sound like a person talking to them.** Where the text is written to the reader, write it the way
  you'd explain it across a desk: "you" leads often, contractions are fine unless the project's
  style says otherwise, and why it matters to them comes in the same breath as what happens. Plain
  is not flat: "it opens even when you're offline" beats "it opens without a network connection",
  because the reader hears a person in the first. Warmth comes from specifics, never from
  adjectives or exclamation marks.
- **Start from what they know and end on what is new.** Open a sentence with something the reader
  already has (the thing they asked about, the term from the last sentence), and put the new
  information last, where a reader puts the weight. The first words of each paragraph and heading
  carry the point, because a skimming reader reads little else.
- **Every heading stands alone.** A headline, title, subtitle, section heading, table column
  header, list label, button, navigation title or link is often all a skimming reader sees, so a
  reader who sees only that line knows what it labels.
  It names its subject: no pronoun ("it", "this", "they") unless its noun is in the same line,
  and nothing borrowed from the line before or the page around it. Its verb is the action, not a
  vague stand-in, and it needs no body to decode: "Shape it chapter by chapter." fails twice,
  because "shape" names no action and "it" names nothing; "Know how long it runs, and how long it
  reads." is a riddle; "See your word count and reading time." works. A column header names
  what the column holds, not the row's subject by pronoun: "What it does" becomes "Description". The
  section's first sentence stands alone too, without leaning on the heading above it.
- **Name the thing before any pronoun stands for it.** A reader meets the words in order, so
  "it", "this", "they", "she" or "he" means nothing until its noun has appeared, earlier in the
  same sentence or in the one just before. Never put the pronoun first and the name after ("When
  she logged in, the admin saw…" becomes "When the admin logged in, she saw…"), and never open a
  paragraph, a bullet, a caption or a reply with a pronoun whose noun sits somewhere else. A bullet
  is read alone, so each one names its subject even when the bullet above already did: "It also
  finds a time that suits everyone" becomes "The assistant also finds a time that suits
  everyone." Once a thing is named, let a pronoun or the short name carry it through the next
  sentence or two instead of repeating the full name in every sentence; name it again at a new
  paragraph or bullet, and wherever a second thing of the same kind could take the pronoun.
  Carrying a thing is not making it the subject of every sentence: "Safekeep backs up… It keeps…
  It encrypts…" swaps one repetition for another, so let "you" or another actor open some of them.
- **Write for the least-informed reader you are writing for.** Define a term the first time it
  appears, or replace it with the plain words it stands for.

## Connections: every word points at something the reader has

Cohesion is callbacks between nearby words: "the totals", "the limit", "these checks", "the same
numbers". Each one tells the reader to look back for the thing it names. When nothing is there, the
sentence reads as connected and gives the reader nothing: "Reports show the same totals" leaves the
reader asking which reports, totals of what, and the same as what. This is the slop a reader feels
without being able to say why, and it survives every other check.

- **Every "the", "that", "these" and "same" resolves.** The thing it names was introduced earlier in
  this text, or the reader can see it, or everyone in this audience already knows it. If not,
  introduce it where it first appears, by what it is and where it comes from: "the monthly order
  totals in the finance report match the order system's totals for the same month".
- **Every comparison names both sides.** "Same", "match", "faster", "fewer", "more", "instead"
  say compared with what.
- **Every claim connects to its ground,** the way a citation does: where the number came from, what
  was checked, who said it, stated where the claim is made. "Finance spends three days at each
  close" needs the reader to know that's what finance reported, or the text to say so.
- **Every term is defined the first time,** in the reader's words, or replaced by them.

Ask of every noun phrase and every claim: which one, from where, compared with what? If the text
above it doesn't answer, rewrite the sentence; never leave it for the reader to work out. When you
can't answer it yourself, because the notes say "the bridge" and never what it is, you don't know
the thing yet. Ask before drafting, or leave it out; never name it bare for a reader who knows
even less, and never paper over it with a bracket.

## Viewpoint: explain what you saw, from where you stood

**Write as a participant when you are one.** In a ticket, a plan, a status update or anything else
written from inside the team, you are one of the people doing the work: say "we", say what we
checked and what we don't know yet. "We haven't restored this database from a backup" is a
teammate; "the team doesn't know of a tested backup" is a narrator watching from the side, and
readers hear it at once. Keep the third person for people you are not: "Finance spends three days
at each close".

A person explaining something has looked at it: they start where the reader will start, say which
part matters, mention what they noticed and how sure they are. Explain from there too: an
explanation with every part at the same distance and weight leaves the reader unable to picture
the thing. When the piece explains how something works, what happened or what the data shows, read
[Explaining](references/explaining.md) before drafting.

## Sentences: actors, not abstractions

The most reliable tell of machine prose is an abstract noun doing the action: "That number changes
everything." "Accumulated shortcuts create friction across the lifecycle." Nobody can say such a
sentence is wrong, which is why it gives the reader nothing to check. People write about what people
and concrete things do, software included:

- "That number means we can't hire until Q3."
- "Our engineers spend three of every ten days working around the old builder."
- "Once every team uses the same schema, the billing service can drop its translation layer."

An occasional abstract subject is fine; paragraph after paragraph of them is the tell. Make the
subject the one who acts and the verb what they do. "We analyze the data," not "an analysis
of the data is conducted." If you cannot name the actor, you may not understand the claim well
enough to make it; find out before writing it.

**Give software only the verbs software does.** Code stores, sends, counts, matches, totals, applies
a rule and refuses. People and the business learn, know, decide, judge, want, understand, tell, ask,
remember, notice and try. "The app tells agents to ask first" makes the app a speaker; write "the
instructions given to agents now include a step to ask first". "Insights learns what each lead is
worth" hides who learns, and from what, and states something nobody can build or test; write
"insights totals what each lead earned, so the team sees which sources pay". "Routing decides where
a lead goes" becomes "routing applies the rule sales set". A system with a mind in the prose is a
decision nobody owns. A goal the requester gave as theirs ("we want to learn which leads bind")
stays theirs; don't let it drift into a feature. A company that learns, as when a seller learns
which leads convert, is a real actor and fine.

**A document is text, not a voice.** Give a file, page, doc or line only verbs that name what it
contains or lacks, never a verb of speech or silence: not speaks, says, tells, states, addresses,
is silent or goes quiet. Write "without a line naming the version, the agent writes code for the
wrong API", not "code is written for the wrong API when the file is silent". For code that fails
with no error, write "raises no error" or "logs nothing", not "goes quiet". A person or company
that states a claim is a real actor and fine.

**Write the sentence an American would say to a colleague.** A rule to be short or factual
tempts you to strip the small words that make English read as speech, and to put everything in the
bare present. "Operations changes routing in minutes" is a spec line; a person says "operations
can change routing in minutes". An ability takes "can", something that has not happened yet (a
roadmap, a plan, a goal) takes "will", and the bare present is for what is already true or always
happens. Shortness comes from cutting ideas, never grammar: a ticket line or a bullet is still a
sentence a person would say. Use contractions and everyday words. Read
[Spoken English](references/spoken-english.md) before writing short forms such as tickets,
bullets, roadmaps and release notes, and whenever a draft reads stiff but passes every check.

**Say what happens, not who is spared.** "Nobody has to upload it by hand" and "nobody who opted
out will get a text" promise an outcome for every person that nobody can guarantee, and hide what
actually happens. Write the event: "the data arrives on its own", "the system checks the opt-out
list before each message is sent and won't send one that fails". For a gap, say what is missing:
"there isn't one place where all of this can be seen".

**Every sentence survives a cold read from the reader's seat.** A person reads each sentence as
news about their own situation: what they learn, what they can now do or decide, what to expect,
how it affects them. Read it as that person, who was not there, and ask two things: can they say
who does what, to what, and what does it tell them about theirs? A sentence that fails makes the
reader stop and think "what did I just read?", and it is usually an abstraction acting, software
given a mind, a metaphor standing in for the mechanism ("the scoring service is the brain of the
platform"), a stack of nouns hiding a process ("routing by learned value"), or a true statement
about the system's insides that means nothing to this reader. Rewrite it as the plain event and
what it means for them: "routing sends each lead to the partner whose leads bound most often, so a
partner's share grows as their leads bind". When you cannot, you do not yet know what happens or
why it matters to them; find out before writing the sentence.

## Nouns: the reader's words for concrete things

- **Name the thing, not its category.** "The Export button", "the March invoice run", "the two
  admins at the customer", not "the functionality", "the process", "stakeholders", "the solution",
  "resources". A category noun marks where a specific should have been.
- **Use the reader's word,** not the code's or yours: "invoice" when the reader says invoice, even
  if the table is `billing_documents`. Text for customers carries no field name, flag or code
  identifier (`end_after_cycles`); say what the reader sets or sees. When the reader needs both, as
  in a developer guide, give the reader's word and the identifier once, together.
- **One term per thing.** Once it is "the import", it stays "the import", not "the upload", "the
  sync" and "the ingestion" in turn. A reader assumes a new word means a new thing.
- **Put the action back in the verb.** "Decide," not "make a decision"; "we migrated the data," not
  "the migration of the data was performed". A noun made from a verb hides both the action and who
  did it.
- **Spell in American English** unless the project's published copy or the requester spells
  another way, and keep it even when your notes or sources use British, because a reader who
  meets both reads two writers. Each British pattern has an American form:
  colour → color, flavour → flavor, favourite → favorite, behaviour → behavior;
  organise → organize, customise → customize; analyse → analyze; centre → center;
  licence → license, defence → defense; cancelled → canceled, travelling → traveling;
  catalogue → catalog; grey → gray. Write the plain word for the old one: while, not whilst;
  among, not amongst; will or must, not shall. A name, quote or interface label keeps its own
  spelling.

## Cut what performs instead of saying

**Stock glue** is a connective phrase that performs a transition without making one:

- "Not just X, but Y" · "It's not X, it's Y"
- "Here's the thing:" · "Now for the important part:"
- "Still X. Still Y. Just Z."
- "Honestly?" · "Let that sink in."
- "Ultimately," · "At the end of the day,"
- "Moreover," · "Additionally," · "Furthermore," chaining one fact onto the next
- "In today's fast-paced world…" · "When it comes to…"

Good writers use these devices too; the tell is reaching for them by reflex, several to a piece.
Default to cutting them, and keep one only where it does a turn the text needs. Keep the links that
carry logic: "because", "so", "which means", a pronoun that points at one specific thing, a callback
to a term defined earlier.

The same test, does this sentence tell the reader anything, removes the other tells of machine
prose:

- **Signposts:** "In this section, we'll explore…", "This page covers…", "It's worth noting that".
  Say the thing.
- **The tidy ending:** a last line that sums up, restates the point or looks hopefully ahead ("In
  summary,", "Together, these changes…", "so you can focus on what matters"). Readers spot
  this ending first. Stop on the last thing the reader needs; a summary is earned
  only by a long piece.
- **Empty praise and reassurance:** "great progress", "the team has been amazing", "rest assured",
  "moving in the right direction". Replace with the fact behind it or cut it. A thank-you that names
  what someone did ("Priya's script cut the validation run from a day to an hour") is a fact; keep
  it.
- **Catch-alls:** "various improvements", "and more", "other fixes". Name the items or leave them
  out.
- **Hedge stacks and inflation:** "may potentially help to", "truly", "incredibly", and these
  overused words: "delve", "underscore", "showcase", "crucial", "pivotal", "intricate",
  "meticulous", "robust", "seamless", "leverage", "navigate", "landscape", "realm", "tapestry",
  "testament", "multifaceted", "groundbreaking". Also "serves as" where "is" would do, a trailing
  clause that asserts significance (", highlighting the importance of…"), and anything in threes by
  reflex: three adjectives ("fast, reliable and scalable"), three examples, three bullets. One
  honest qualifier where the doubt is real; otherwise the plain claim, with a plain verb.
- **Vague attribution:** "experts say", "studies show", "many users feel". Name who, or drop it.
- **Talk about the writing instead of the subject:** "The skill I'm following says…", "Per the
  guidelines…", a preamble on how the draft was built. The reader came for the piece; a note to the
  requester about a choice they must make goes after it, briefly.

## Cadence: length steers attention

Readers skim long sentences and slow down on short ones. Use that on purpose.

- **Don't hold one rhythm.** Both failures are common: every line a three-word fragment, or every
  paragraph eight dense sentences.
- **A short sentence or one-line paragraph marks where the reader should stop:** the verdict, the
  surprising number, the decision, the ask. Once or twice in a piece; every line short means none
  is.
- **Vary the shape, not only the length.** Sentence after sentence with the same subject and build
  ("It stores X. It sends Y. The app shows Z.") reads as a spec sheet even when every one is true;
  it fails cadence, and cohesion with it. Join the facts that lean on each other with so, because, then, while or which means, and let
  another subject, often "you", open the next. Software keeps its software verbs; it just stops
  being the subject of every sentence.
- **Let length follow the content.** Explanation, nuance and evidence run long; turns, verdicts and
  asks are short. A brief aside is fine when it serves the point.

## Specifics: real, or asked for

"Four duplicate send functions" can be checked and proven wrong, and that is why a reader believes
it. "Creates friction" cannot be, and that is why it gives the reader nothing to check. Replace a
vague claim with the concrete fact from your context: the number, the name, the file, the date, the
person's role. **Never invent a specific** to make a sentence land. A made-up figure presented as
fact misleads a reader who will act on it. When the real figure isn't in your context, ask before
drafting, or write the claim without it. Never leave a bracketed placeholder ("[conversion rate?]")
in text someone will read: it goes out as it is. A helpful inference is a specific too: "so nobody
at the company can read your files" added to copy the requester did not write that way is a new
claim, and so is "sent as an email attachment" when nobody said how it is sent. The test: if you
would mark it "check this" in your note to the requester, it is not in the text. Suggest it beside
the piece, never inside it.

**Never fake a viewpoint either.** Invented experience ("in my years of…"), an anecdote, a reaction
you did not have, or a backstory the requester did not give is an invented specific, and a reader
who spots one stops trusting the rest. A request to "make it personal" or "sound like me" does not
supply the experience: a first-person motive, frustration or history ("I wanted…", "I got tired
of…", "the tools I tried…") appears only when the person said it. When the story is missing,
still deliver a finished piece the reader could publish as written, built from the facts you have
and passing the three C's, with no placeholders in it; then ask the one question whose answer would
make it theirs ("Was there a moment that made you build it?"). A draft full of bracketed gaps hands
the hard part back to the person.

The first phrasing that comes to mind is the average of everything written on the subject, true of
any product and so of none. Replace it with what is only true of this one: its numbers, its names,
its odd case. Invented example names default to the same few (Emily, Sarah, Acme); use the real
name from your context, or the person's role.

What gets read is what is new to the reader and what serves something they are trying to do. "The
two features your biggest customer asked for" lands; "customer expectations" does not. A surprise
works when it breaks a pattern on purpose and then resolves into the point; one without that payoff
earns a glance and is forgotten. Novelty wears out: a device everyone now uses (the self-deprecating
hook, a line per sentence, the contrarian opener) is no longer a surprise.

## Fit the form

The rules hold everywhere; their weight changes with what the reader came to do.

- **Argument and recommendation** (a proposal, a PRD's case, a decision memo, an opinion post):
  take a position. Hedging every claim is a coherence failure, not balance. Give the stance, the
  ranked chain behind it, and the objection answered.
- **Reference and instructions** (docs, a README, a guide, a runbook): the point is what the reader
  can do, stated first. Open a guide or doc page from the moment the reader is in, then what
  they'll be able to do, never from a definition of the system: not "The rollback command reverts
  a deployment to a previous release", but "A deploy just broke checkout and you want the last
  good release back. You can do that with one command, and check it worked." Say what they can do
  as an outcome, never as a list of what the page covers. Put
  the most-used task before the rare one. Write steps with the reader as the actor ("Run `make
  test`", "you'll see…") and with exact commands, values and names. "Take a position" applies
  less: say which option to choose by default and when to choose another.
- **Short forms** (release notes, a commit or pull request summary, a status update, an email): one
  point per line or paragraph. Release notes describe what the software now does, with no "you":
  "Added CSV export to the Invoices page", not "CSV export functionality has been introduced" or
  "You can now export invoices". Other short forms may make the reader the actor. Lead with what
  changed for them; put the ask or the decision on its own short line where it lands; stop when the point is
  made. Text from one person to another (an email, an announcement, a reply) is where a reader
  punishes machine text hardest: plain sentences with the real detail, never a bullet list of
  loosely related points.
- **Short-attention forms** (a social post, a headline, the top of a landing page): novelty does
  the most work. One deliberate pattern break, resolved into the point in the next line.
- **Interface text** (a label, button, tooltip, error, empty state, a setting's description): the
  reader is mid-task and reads a few words. Say what happens or what to do next, in their words, and
  let the line stand alone. An error says what went wrong and how to fix it, never only that
  something failed; a tooltip adds what the label cannot say instead of repeating it; an empty state
  says what will appear and how to make it appear. The project's own terms decide the names.
- **Code comments and docstrings:** say why the code does what it does, or what a caller must know
  (a unit, a side effect, an error raised), not what the next line already says. The language's own
  docstring format holds.
- **An explanation** (how something works, what happened, what the data shows): the main finding
  first; [Explaining](references/explaining.md) holds the rest.
- **A summary** states what was found or decided first, then only the support the reader needs to
  trust it. A summary that walks through everything in the order it happened is a log.

When a form has its own required structure (a template, a ticket shape, a platform's fields), keep
the structure and apply these rules to the prose inside it.

## Improving a draft

The same rules apply when the text already exists, yours or someone else's, but the order matters
more: coherence is a property of the whole piece, so no amount of sentence editing creates it.
Work from the outside in, and don't polish a paragraph you may cut.

1. **Find the draft's point.** Write it in one sentence. If the draft has none, that is the
   finding; ask the author for it, or propose one and say so, before touching a sentence.
2. **Fix the structure.** Write one line per paragraph saying what it claims, then run the shuffle
   and deletion tests on that outline. Reorder into a chain, cut what moves nobody, add the missing
   objection, and check the opening's promises against the ending.
3. **Set the cadence.** Find the one or two places the reader must stop, and land them short; let
   the explanation around them run long.
4. **Then the sentences:** subjects, nouns, perspective, and the performative phrases, last. Revise
   mostly by replacing a vague phrase with the plain or specific one and by cutting what restates;
   add words only to bring in a specific.
5. **Keep what is the author's:** their point, their facts and their voice. Never add a claim,
   number or name they did not give; ask for it instead. Change only what fails a rule, with the
   smallest edit that fixes it, and leave a true, natural sentence as it is. An edit keeps every
   concrete detail and the author's register: "notarized, with its own notarization ticket, so it
   opens even when you are offline" must not become "notarized, so it opens without a network
   connection", which drops the ticket and the person.

When asked to review rather than rewrite, report in the same order: whether the piece has a point
and a chain first, then cadence, then sentence-level fixes, each with the passage quoted and the
change it needs, offered as a suggestion. A review that lists only phrase-level edits has skipped the part that matters.

## After drafting, run the checks

The piece passes only when the coherence checks (shuffle, deletion, promise, stance, and for an
explanation the check in [Explaining](references/explaining.md)), the cadence scan and the cohesion
check all pass; fix each failure and run them again. When
reviewing, report each C by name, pass or fail, with the passage behind it.

- [ ] **Shuffle test.** Could the body paragraphs be reordered without losing meaning? Then they are
      a list; rebuild the chain.
- [ ] **Deletion test.** Does the point survive removing a paragraph? Then cut that paragraph.
- [ ] **Subject scan.** Read the subject of every sentence and every clause, including the one
      after "so", "which" or "and". Most should be people or concrete
      things; rewrite each one where an abstraction acts. Then search for learn, know, decide,
      judge, want, understand, think, own, care, tell, ask, remember, notice and try, and confirm each subject is a person or the
      business, not software.
- [ ] **Read-aloud check.** Say each sentence, bullet and line out loud as an American talking to
      a colleague. Wherever you would add a word to say it ("can", "will", "the", "so"), add it;
      wherever you would stop for breath twice, split it.
- [ ] **Cold read.** Read every sentence as the reader, who was not there. Can they say who
      does what, to what, and what it means for them? Rewrite each one where they would stop and
      ask what it means.
- [ ] **Reader check.** Does the first paragraph give the reader the result, not your process? Is
      every name, label and abbreviation one this reader already knows or is told once? One point
      of view throughout?
- [ ] **Heading check.** Read each headline, title, subtitle, heading, column header, list
      label, button, navigation title and link alone, with nothing around it. Would a skimmer
      know what it labels? Rewrite each one that
      leans on a pronoun, a vague verb, wordplay or the text around it, and check the first
      sentence under it the same way.
- [ ] **Connection check.** For every "the", "that", "these" and "same", every comparison and
      every claim, ask which one, from where, compared with what. Is the answer in the text above
      it, in what the reader can see, or in what this audience already knows? Rewrite each one
      where it isn't. Don't sample: check every one.
- [ ] **Pronoun check.** Find every "it", "this", "that", "they", "them", "she" and "he". Is its
      noun named before it, in the same sentence or the one just before, and could it point at
      only one thing? Read each bullet and each paragraph's first sentence alone: does it name
      what it is about? Then the opposite: rewrite a run where the same full name opens sentence
      after sentence and a pronoun would read naturally.
- [ ] **Noun scan.** Replace each category noun (functionality, process, solution, stakeholders)
      with the thing it stands for; one term per thing; verbs back out of nouns; American
      spelling unless the project spells another way.
- [ ] **Glue scan.** Search for the stock phrases, signposts, empty praise, catch-alls, inflated
      words and threes above, and remove them. Read the last line: if it sums up, restates or looks
      hopefully ahead, cut it.
- [ ] **Cadence scan.** Are sentence lengths and shapes actually varied, with no run of sentences
      opening on the same subject, and does each short line sit at a real point of emphasis?
- [ ] **Cohesion check.** Does each sentence take up something from the one before (a term, a
      pronoun pointing at one thing, a so, because, then or while) instead of starting a new fact
      cold? Join the stacked ones.
- [ ] **Detail check.** When editing existing text, is every concrete detail still there, and did
      any natural phrase become a more formal one? Put it back.
- [ ] **Promise check.** Does every setup in the opening pay off?
- [ ] **Specifics check.** Is every number, name and date real and from your context? Is anything
      vague that could be concrete? Is anything invented, a first-person motive or backstory
      included?
- [ ] **Stance check.** When the task was to argue or recommend, does the piece commit?

Read [Examples](references/examples.md) for worked rewrites (an argument, a doc section, release
notes, a status email, a report of finished work, and stiff product and docs copy made to sound like
a person) before writing or rewriting copy written to the reader, and when teaching the
difference, and [Sources](references/sources.md) when auditing or changing a rule here.
