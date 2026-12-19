# Flowcharts and diagrams

Read this before drawing a diagram. A diagram is a map of what the page says, drawn so the shape of the
thing is visible before a word is read. **A reader should be able to trace the main path with a finger in
a few seconds**, and find where their own case leaves it.

Diagrams are fenced `mermaid` blocks. GitHub draws them, and so does Rundesk, in its own dark colors
with Mermaid's strict security: no scripts, no clickable boxes. A block that does not parse is shown as
its code with Mermaid's error under it in Rundesk, and as an error box on GitHub; the docs check does
not parse diagrams, so open the page to see it draw. An agent reading the raw file reads the block as
text, which is why its labels are the page's words.

## When

- **Draw when the thing branches, loops, or passes between parts.** A decision that takes three clauses
  to say, a retry, a hand-off between services. A straight run of steps is a numbered list, not a
  diagram.
- **One question per diagram** ("what happens to a refund request"), said in the sentence that
  introduces it. A diagram answering two questions is two diagrams.
- **One level of detail, about ten steps at most.** A step with its own inner flow is one box, and its
  flow gets its own diagram, on its own page if it needs one. A reader who wants every step follows the
  footnotes.
- **A diagram describes what is built.** A flow the code does not have yet is tracked work, not a
  drawing.

## Kind

| The question is about | Draw | Mermaid |
|---|---|---|
| Steps and the choices between them | a flowchart | `flowchart` |
| Messages between parties, in order | a sequence diagram | `sequenceDiagram` |
| The states one thing moves through, and what moves it | a state diagram | `stateDiagram-v2` |
| The records a feature stores and how they relate | an entity diagram | `erDiagram` |
| Stages of a built run over time, and which wait on which | a timeline | `gantt` |

- **A flowchart that is really one thing changing state** (draft, approved, archived) reads better as a
  state diagram. One whose boxes are mostly "send" and "receive" is a sequence diagram.
- **An entity diagram on a feature's page shows what a person can see or change**, named as the page
  names it: an invoice has many lines. Columns a reader never meets stay out there. The database's own
  page draws the whole schema instead, as [Database schemas](database-schemas.md) describes.
- **A timeline shows a run the system makes**, such as a release pipeline's jobs, never a plan of work.
  Planned work is tracked elsewhere, never drawn.

## Shapes

One shape, one meaning, in every flowchart. These are the standard flowchart symbols, and a reader who
has seen a flowchart knows them already.

| Shape | Means | Mermaid |
|---|---|---|
| Rounded ends | where the flow starts, or one way it ends | `id(["Refund requested"])` |
| Rectangle | a step: something is done | `id["Find the charge"]` |
| Diamond | a decision | `id{"Charge found?"}` |
| Double-sided rectangle | a step drawn in its own diagram | `id[["Issue the refund"]]` |
| Cylinder | stored data read or written | `id[("Charges")]` |

- **No shape, color or line style for decoration.** A reader looks for meaning in every difference and
  finds none.
- **Never set colors**: no `style`, `classDef`, `linkStyle` or `%%{init}%%` theme line. The diagram is
  drawn in Rundesk's dark theme and in each other viewer's own theme, and a color written into the block
  suits one of them. Color never carries meaning alone; it is lost to a reader who cannot see it.

## Direction and paths

- **Top to bottom, or left to right**, the way a page is read. Left to right (`LR`) for a short chain of
  about six boxes, top to bottom (`TD`) for longer or deeply branching flows.
- **The main path runs straight**; exceptions, refusals and failures branch to one side and stay there.
- **Lines never cross.** Reorder the boxes, or split the diagram. A crossing is where a reader loses the
  path.
- **A line back against the direction is a loop**, labeled with why it goes back.
- **One start, an end for each distinct outcome, and every path reaches an end.** Two arrows that end the
  same way meet at one end; a box with no way out is a question the diagram left open.

## Groups

When a flow passes between parts (services, teams, stages), put each part's steps in a labeled
`subgraph`. The reader sees the parts before the steps, and every arrow from one group to another is a
hand-off.

- **Group only a flow that passes between parts and runs past about six boxes.** A shorter flow, or one
  that stays inside one part, gets no groups: a box around everything separates nothing.
- **Each group is a part the page names**, as a noun phrase in the page's words ("Support", "Billing
  service", "Review"), never a position or catch-all label such as "Step 1" or "Other".
- **Every step sits in one group or in none**; a start or an end may sit outside. Groups do not nest,
  and they add no steps: the ten-step limit holds across the whole diagram.
- **Grouping is by subgraph, never by color.** The rule against setting colors holds here too: no
  `style` or `classDef` line on a group, because a viewer's own theme draws it.
- **Close each group with lowercase `end`**, on its own line. It is the one place a flowchart writes `end`,
  which is why a label or id is never lowercase `end`.

## Labels

- **A step is a verb and its object**, sentence case, present tense: "Find the charge". Not a noun alone
  ("Charge"), and not a sentence with a full stop.
- **A decision is a short yes-or-no question**: "Charge found?". It is the only place a question is the
  right name, because the reader is choosing which way to go. Where the outcomes are not yes and no, label
  the exits with the outcomes ("Charge OK", "Charge declined").
- **Every exit from a decision is labeled**, and yes and no leave in the same order in every diagram.
- **An end is the outcome, as a noun phrase**: "Refund issued".
- **In a sequence diagram**, a participant is a part the page names ("Browser", "Server", "Payment
  provider") and a message is what is sent, as a verb phrase: "Send the card token".
- **In a state diagram**, a state is an adjective or past participle ("Draft", "Archived") and a
  transition is labeled with what moves it ("Approve", "30 days idle").
- **The page's words, exactly.** A box calls a thing what the page calls it, and a name the software owns
  has its own case. No abbreviations: they are the first thing a reader stops to decode.
- **About five words a label**; break a longer one with `<br/>`, which is Mermaid's own line break inside
  the block. A label that needs more than two lines is two steps.

## Syntax traps

- **Quote every flowchart label** (a state or sequence label is written bare after its colon), and
  write ids short and plain (`find`, `found`, `issued`), so punctuation in a label cannot break the
  diagram.
- **Write `End`, never `end`, as a flowchart label or id.** Mermaid reads lowercase `end` as the close of
  a block, and the diagram fails to draw. In a sequence diagram `end` closes `alt`, `loop` and `opt`
  blocks, so it never appears as a message.
- **`click` lines and links inside boxes do nothing** under strict security; link from the text instead.

## On the page

- **Introduce it with a complete sentence** that says what the diagram shows and carries its citation,
  and put the diagram straight after. The block itself cites nothing.
- **Every box and arrow is something the cited code does**, in the order it runs. Never draw a step the
  code does not have.
- **The text still says everything the diagram shows.** A reader who cannot see it, an agent reading
  the raw file, and a search all depend on the prose.
- **Give it `accTitle` and `accDescr`** inside the block: a noun phrase naming the flow, and one or two
  sentences saying what it shows. Screen readers announce both.

## Worked example

A first draft, as one often looks:

```mermaid
flowchart RL
  A[Refund] --> B{Check}
  B --> C[OK]
  B --> D[issue refund to customer and email them a receipt.]
  C --> E[end]
```

- **Direction:** right to left, against the way the page is read.
- **Labels:** "Refund", "Check" and "OK" are nouns and adjectives; a reader cannot tell what is done or
  asked.
- **Decision:** the exits carry no labels, so either path could be the yes.
- **One box doing three things** (issue, email, receipt), in a sentence with a full stop.
- **Ends:** no start shape, no named outcome, and a lowercase `end` that stops the diagram drawing at all.

The same flow, drawn to these rules:

````markdown
A refund is issued only once its charge is found; otherwise the request is refused.[^refund]

```mermaid
flowchart LR
  accTitle: Refund request
  accDescr: A refund request finds its charge, then either issues the refund and sends a receipt, or refuses the request.
  requested(["Refund requested"]) --> find["Find the charge"] --> found{"Charge found?"}
  found -- "Yes" --> issue["Issue the refund"] --> receipt["Send the receipt"] --> issued(["Refund issued"])
  found -- "No" --> refused(["Request refused"])
```

[^refund]: [`refund()`](../../src/billing/refund.ts) looks up the charge, refuses an unknown one, and
    sends the receipt after issuing.
````

It is introduced by a cited sentence that says the same thing, reads left to right, holds the usual path
in one straight line, names every step with a verb, asks one question and labels both answers, and ends
in two named outcomes.

A flow that passes between parts, grouped:

````markdown
Support reviews a refund request before the billing service issues it; a request support declines never
reaches billing.[^review][^refund]

```mermaid
flowchart TD
  accTitle: Refund request across support and billing
  accDescr: Support reviews a refund request; a declined one ends there, and an approved one passes to the billing service, which finds the charge and either issues the refund and sends a receipt, or refuses the request.
  subgraph support ["Support"]
    requested(["Refund requested"]) --> review["Review the request"] --> approved{"Approved?"}
  end
  subgraph billing ["Billing service"]
    find["Find the charge"] --> found{"Charge found?"}
    found -- "Yes" --> issue["Issue the refund"] --> receipt["Send the receipt"]
  end
  approved -- "Yes" --> find
  approved -- "No" --> declined(["Request declined"])
  found -- "No" --> refused(["Request refused"])
  receipt --> issued(["Refund issued"])
```

[^review]: [`review_refund()`](../../src/support/refunds.ts) records support's approval or decline, and
    passes an approved request to billing.
[^refund]: [`refund()`](../../src/billing/refund.ts) looks up the charge, refuses an unknown one, and
    sends the receipt after issuing.
````

Each group is a part the page names, and the one arrow between them is the hand-off. Shapes, labels and
yes-before-no exits follow the rules above, and no color is written.

A state diagram, for one thing changing state:

````markdown
An invoice moves from draft to sent to paid, and is archived thirty days after it is paid.[^states]

```mermaid
stateDiagram-v2
  accTitle: Invoice states
  accDescr: An invoice moves from draft to sent to paid, and is archived thirty days after payment.
  [*] --> Draft
  Draft --> Sent: Send
  Sent --> Paid: Payment received
  Paid --> Archived: 30 days after payment
  Archived --> [*]
```

[^states]: [`InvoiceStatus`](../../src/invoices/status.ts) allows only these moves; `archive_paid()`
    runs after `ARCHIVE_AFTER_DAYS` (30).
````

## Last pass

1. **Trace the main path** from start to end without reading the branches. It takes seconds.
2. **Read it against the code, arrow by arrow.** Every box is a step the code takes, every diamond a
   condition it tests, in the order it runs. A drawing of how the thing was meant to work is wrong.
3. **Read only the labels.** Steps are verbs with objects, decisions are questions, ends are outcomes,
   every decision exit is labeled, and each group names a part the page names.
4. **Count.** About ten steps at most, no crossing lines, one start, every path at an end.
5. **See it draw**, in Rundesk, on GitHub or in any Mermaid renderer; a block that fails shows its error.
6. **Cover the diagram and read the page.** Everything it showed is still in the text, cited.

## Sources

- ISO — [ISO 5807:1985, documentation symbols and conventions for flowcharts](https://www.iso.org/standard/11955.html):
  the standard symbols and conventions.
- IBM — [Flowcharting Techniques, C20-8152](https://www.bitsavers.org/pdf/ibm/generalInfo/C20-8152_Flowcharting_Techniques.pdf):
  flow runs top to bottom and left to right, flowlines do not cross, the main line is recognizable, and
  not every detail is charted.
- Bruce Silver — [BPMN Method and Style rules](https://www.trisotech.com/bpmn-style-rules/): activities
  labeled verb-object, end states named for the outcome, about ten activities to a level.
- W3C — [Complex images](https://www.w3.org/WAI/tutorials/images/complex/): a short description to
  identify a diagram, and a long description of what it shows.
- Mermaid — [Flowchart syntax](https://mermaid.js.org/syntax/flowchart.html),
  [State diagrams](https://mermaid.js.org/syntax/stateDiagram.html),
  [Sequence diagrams](https://mermaid.js.org/syntax/sequenceDiagram.html) and
  [Accessibility](https://mermaid.js.org/config/accessibility.html): shapes, directions, quoted labels, the
  lowercase `end` that breaks a flowchart, and `accTitle` and `accDescr`.
