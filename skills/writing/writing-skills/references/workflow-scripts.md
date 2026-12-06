# Workflow scripts

A script belongs in a skill when the work is deterministic, repeated, and better done identically
every time than described in prose for an agent to reinterpret. Prose describing an exact sequence
is a script that has not been written yet, and every agent that reads it reconstructs it slightly
differently.

## Make a script earn its place

Ship a script when it replaces work an agent would otherwise redo each time: a transformation with
one correct answer, a validation with a fixed rule, an assembly step with an exact order.

Leave it out when the work needs judgment that changes with the situation. A script that encodes a
decision an agent should be making removes the reasoning without removing the responsibility.

A strong signal: if several runs of the same task each produce a near-identical helper, write that
helper once and point the skill at it.

## Scripts that give an agent facts

The most useful script in a skill is often a small one that answers a question the skill's rules
depend on: how many words, which rows break the limit, does this file parse, do these two lists
match. Without it each agent counts by eye or writes its own helper, and the answers differ.

- **Find them in the skill's own rules.** Every "at most", "under", "exactly", "every" and "none"
  is a check a script can run. Offer one for the checks an agent would get wrong or skip.
- **One purpose, very small, and deterministic.** A script answers one question, in a few dozen
  lines an agent could read in a minute, and gives the same answer for the same input every time:
  no clock, no randomness, no network, nothing read from the machine it runs on. A second
  question is a second script, never an option on the first.
- **Keep it to one file that runs anywhere the skill does:** Python with only its standard
  library, or the language the skill's own stack already has, with no install step, no network
  and no account. A skill is copied into projects that have nothing else of yours.
- **It reports and never repairs.** It prints the count, the failing lines or `ok`, and leaves
  the fix to the agent, whose judgment the skill exists to guide.
- **Ship it tested.** Keep its tests with the skill's source and run them whenever the script
  changes; [Test the contract](#test-the-contract) says what they cover. A script that is wrong
  is wrong identically for everyone who has the skill.
- **Say in the skill when to run it** and what its answer means, at the step that needs it, so
  the agent runs it instead of reading it.

## Define the contract

State, in the skill or beside the script, what it takes and what it returns:

- **Inputs** — arguments and their order, what each means, which are required.
- **Output** — what lands on standard output, and what lands on disk.
- **Exit codes** — zero for success, and what each failure code means.
- **Side effects** — every file or directory it creates, changes or removes.

An agent that knows the contract can use the script without reading it. An agent that does not will
read it, and pay for the whole file.

## Bound the output

Whatever a script prints enters the context of the agent that ran it. Print what the next decision
needs and nothing else: a count rather than the rows, the failures rather than every check, a path
rather than the file.

Give a long result a file and print its path. A script that prints a thousand lines costs more than
the work it saved.

## Fail honestly

Exit non-zero when the work did not happen. An agent reads a zero exit as success and moves on, so
a script that swallows its own failure produces a confident wrong result downstream — the most
expensive failure mode there is.

Say what failed and what would fix it. `no input file at <path>` ends the task; `error` starts an
investigation.

Never repair state the caller did not ask about, and never widen a script's authority to make a
failure go away.

## Test the contract

Test what the contract promises: each documented exit code, the empty input, the input that is
already correct, and the malformed input. Those are the cases an agent hits in practice and the
ones a demonstration run never covers.

Run the script directly, the way the skill tells an agent to run it. A test calling an internal
function proves the function works and leaves the entry point — the only part the agent uses —
unproven.
