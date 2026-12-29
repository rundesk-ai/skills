# Forms and feedback

Use these patterns when a flow collects data, waits on work, reports a result, or recovers from a
failure.

## Ask only what the task needs

Good: keep persistent labels, add a hint only when most people filling the field need it, as one
short sentence with no full stop, and accept harmless format variation.

Bad: use placeholders as labels or reject harmless punctuation and spacing differences.

Use the user's language, not database or implementation names. Preserve familiar values and choices
when the form reloads.

## Validate for recovery

Good: after submission, retain every safe value, identify each invalid field beside the control,
summarize errors for a long form, and move focus deliberately to the summary or first error.

Bad: clear the form, show `Invalid input`, use color alone, or place an error toast far from the
field with no way to reach it.

```text
Good: Enter an end date on or after 7 August 2026.
Bad:  Validation failed: date_range_invalid.
```

Accept unambiguous variations before reporting an error. Validate on submit by default; add earlier
validation only when evidence shows it helps, and do not report an error while the user is still
entering the value.

Show a field's error in place of its help text, not stacked under it, and write the error so it
still says whatever the help said that the person needs to fix the value.

## Do not hide the route to validation

Good: the primary action remains available and submission explains every missing or invalid value.

Bad: the submit button stays disabled with no explanation, forcing the user to hunt for the field
that would enable it.

Disable an action only when it truly cannot operate. Put the reason and the step that enables it
nearby. Do not use low contrast as the only disabled signal.

## Make Enter submit once

Good: Enter in a single-line field submits the form, including a form whose submit button sits
outside the form element; associate that button with the `form` attribute so it is still the form's
default button. While the action is running, Enter does nothing. A field that uses Enter itself,
such as a multi-line text area or an open list of suggestions, keeps it.

Bad: Enter does nothing because the dialog's footer button is not part of the form, or a second
Enter while saving creates a second record.

## Show pending work without creating duplicates

Good: activation immediately keeps the button's width and name, adds a progress cue, prevents accidental
repeat activation, and leaves cancellation available only when cancellation is real. When repeated
submission can duplicate an effect, guard it at the owning system boundary as well as in the UI.

Bad: nothing changes after activation, so users click again; or the button disappears and the page
provides no current state, outcome, or recovery.

```text
Good: [spinner]         → Changes saved
Bad:  [Save]            → no visible response
```

Use determinate progress only when it reflects measured completion. Do not animate a fabricated
percentage. For background work, say that the request was accepted, where its state can be checked,
and what happens next.

Acknowledge the press at once, and hold a spinner or skeleton back for about 300 ms, so work that
finishes quickly never flashes one. Put words beside a spinner: when a Reduced Motion setting holds
it still, a motionless mark reads as nothing happening, and the words still say what is.

A button is the exception. Its spinner shows with the press, stays for at least 300 ms so that it doesn't
flicker, and holds nothing up. It stands in the place of its icon, or of its label when it has none,
so that the width stays, and its name stays for assistive technology. Under Reduced Motion the spinner
pulses instead of turning.

## Put feedback where the effect happened

Good: update the affected content and announce a concise status without unexpectedly moving focus.
Keep a durable receipt or reference for consequential transactions.

Bad: use an ephemeral toast as the only evidence that payment, deletion, publication, or another
high-impact action completed.

Status feedback answers: what happened, to what, whether it is complete, and what the user can do
next. Error feedback adds a recovery action. Do not expose stack traces, transport codes, or internal
identifiers as the explanation. Make error text selectable, so a person can copy it into a report.

Let an attention mark, such as a pulsing dot on a new item, animate a few times and then rest.
Motion that never stops pulls the eye from the task.

## Design empty and partial states as workflow states

Good: distinguish “no items yet,” “no matches,” “not permitted,” and “failed to load,” preserving
filters and offering the relevant next action.

Bad: show one generic blank panel for every cause or manufacture sample data and fake metrics to make
the screen look complete.

## Confirm completion and consequence

Good: after a transaction, state that it completed, include a reference when one exists, say what
happens next when the user cannot see it, and provide the likely continuation.

Bad: return to the initial form with no confirmation or show `Success` without naming what succeeded.

Before an irreversible action, give the user a chance to verify the target and consequence. After a
reversible action, prefer a visible undo path over repeated confirmation friction.
