# AGENTS

`newsletter` runs the email newsletters of a regional newspaper: sign-ups, issues, sending, bounces
and reports. Node 20+, no dependencies, ES modules. Three topics have 40,000 readers between them,
and 12 editors write and approve the issues.

One process runs everything, and `Desk.tick` is called once a minute; a tick finishes before the next
begins. Each tick sends one batch of 500, so an issue takes up to an hour and a half to go out, and a
few readers leave during every issue. The mail provider refuses a batch several times a week. It
accepts or refuses a batch whole.

## Rules

- **A reader gets issues only after confirming**, by the link mailed at sign-up.
- **A reader gets each issue once**, whatever happens while it is being sent.
- **A reader who leaves gets nothing more**, from the moment they leave. Reporting an issue as spam
  counts as leaving.
- **An address is dropped after one hard bounce, or three soft bounces in a row.** A full mailbox is
  a soft bounce, and many readers have one now and then.
- **An issue goes out only after a second editor approves it**, and any later edit needs a new
  approval.

Editors pick topics from a list. They read the report after every issue to compare it with the last.

## Test

```sh
npm test
```
