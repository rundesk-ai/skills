# Fallback GitHub pull-request template

Use this only when the target repository has no applicable pull-request template. A reviewer decides
in under a minute whether to read the diff, so the body says why the change is needed, where to
start reading, what could go wrong and how it was checked, never what the diff already shows. Fill
each section by the rules in [Write the merge case](pull-requests.md#write-the-merge-case).

````md
## What this PR does / why we need it

<!-- Two to four sentences: the problem as someone meets it, its cost, and the one fact that explains it. -->

## What changed

<!-- One to three sentences, or a bullet per change, and the file or function to open first. -->

## What to look out for

<!-- Up to three one-line bullets, a **Breaking:** or **Risk:** one first; or "Nothing special" and why. -->

## How did you test this change?

- [x] <!-- The test that failed before and passes now. -->
- [x] <!-- Each check run on this exact head, with what it showed. -->
- [ ] <!-- What wasn't run, and why. -->

<!-- One standalone `Closes #<number>` line per completed issue; `Refs #<number>` for partial work. -->
````
