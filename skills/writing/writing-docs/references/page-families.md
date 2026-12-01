# Page families

Read this before organizing a set of pages, and before writing a page whose siblings are the same kind of
thing as it. It holds how to find a family, how to design the layout its members share, what the folder's
`README.md` holds, and a family written well and written badly.

The example is a family of notification channels, chosen because most applications send notices more
than one way. Your family will be something else: the brands under a sites folder, the providers under
payments, the plans under pricing. Nothing about the method changes.

## Families

A **family** is a set of pages about things of one kind: each member is one instance of the same class of
thing, and a reader asks every member the same questions. **Every member shares one layout**: the same
headings in the same order, and the same infobox groups and labels. A reader who has read one member
knows where to look on every other, and can set two side by side.

- **The test is the folder's subject followed by "such as".** "Notification channels, such as email and
  text messages" names a family. "Billing, such as invoices and the refund settings" does not: an invoice
  and a settings file are different kinds of thing, and each page has the shape its own subject needs.
- **One kind, one folder.** The members live in one folder, whose `README.md` introduces them. A family
  spread across folders cannot be compared, because no page shows its members together.
- **Two members make a family.** A page written alone has its own shape. When a second page of its kind
  arrives, design the layout for both, and rewrite the first page to it.
- **A family is complete.** It has a page for every member the product has, counted from the code and the
  published copy, never from the pages that exist. The member most often missing is the main one, built
  first and never written about.
- **A reference page already has a layout.** Commands, endpoints, settings files, events and functions
  take theirs from [Reference pages](reference-pages.md), and a family of them shares that layout.

Nothing enforces a family's layout; the docs check does not compare siblings. The `README.md` states the
layout, and a reviewer holds each member to it.

## Layout

**Design the layout once, for the whole family**, before its members are written or rewritten.

1. **List the questions each reader asks of every member**: whoever decides what the product is for, a
   teammate, a customer when the family is for customers, an agent. Take the questions, not the facts the first page happened to hold.
2. **Name each answer as a heading**, by the naming method in `SKILL.md`: how fast a notice arrives is
   **Delivery**; how many can be sent is **Limits**; what happens when one fails is **Failures**; how a
   person stops them is **Opting out**.
3. **Order the headings as a reader meets the thing**: what it does first, then its limits, then how it
   fails.
4. **Choose the infobox rows the same way**: the names and figures a reader compares across members, in
   the groups [Infobox](infobox.md) describes, with the same label on every member.
5. **Show the layout to the person you work for before rewriting existing pages to it**, because it
   decides what every member covers.

Each member then follows the layout:

- **The same headings, in the same order.** A heading that does not apply to a member is left out, never
  renamed or replaced by another. An empty section is never written.
- **The same infobox groups and labels, in the same order**, each filled with the member's own value. A
  value the member does not have is left out.
- **A section the others lack changes the layout.** Add it to every member it applies to, or give that
  member a page of its own beneath it. A member with sections of its own can no longer be compared section
  by section.
- **`###` headings follow the member.** Inside a section of the layout, a member divides its content as
  its own subject needs.
- **A member's title names only what sets it apart**: **Email**, not "Email notification channel".

## The folder's home page

The family's `README.md` is its front page, never one of its members, and a page like any other: front
matter, a lead, a citation on every sentence and row that states something.

- **Its lead says what every member has in common and names the sections each member covers**, so a
  reader knows the layout before opening a member.
- **A home page that is only its table still has a lead**: one cited sentence naming the family's
  subject in bold once.
- **It lists every member in one table**: a row for each member and a column for each value the members
  share, so the members compare at a glance and a missing member shows as a missing row. Each row links
  the member's page.
- **Every row cites in one of its cells**, like any table, from the code the member page cites.
- **The table is written by hand, from the members' infoboxes**, so a change to a member's value changes
  the table in the same change. A table that disagrees with its member pages is worse than none.
- **A fact true of every member is stated once, here**, and each member links to it rather than repeating
  it.

---

## Done well

`docs/03-notifications/channels/README.md`:

```markdown
---
title: Notification channels
subtitle: email and text messages, their delivery, limits and retries
---

**Notification channels** are the ways the app tells a person that something happened to their
account: an order shipped, a payment failed, a password changed.[^channels] Each channel's page covers
delivery, limits, failures and opting out: [Email](email.md) and [Text messages](text-messages.md).

| Channel | Delivery | Daily limit | Retries |
|---|---|--:|---|
| [Email](email.md) | within a minute[^email] | 50 | 3, over an hour |
| [Text messages](text-messages.md) | within ten seconds[^sms] | 10 | — |

Every notice is also listed on the account page, whether or not a channel sent it.[^list]

[^channels]: [`CHANNELS`](../../../src/notify/mod.ts) lists email and text messages, each sent for
    shipping, payment and password events.
[^email]: [`EmailChannel`](../../../src/notify/email.ts) sends within `EMAIL_DELAY` (60 s), at most
    `EMAIL_DAILY` (50) a day, retrying 3 times.
[^sms]: [`SmsChannel`](../../../src/notify/sms.ts) sends within `SMS_DELAY` (10 s), at most `SMS_DAILY`
    (10) a day, and never retries.
[^list]: [`record_notice()`](../../../src/notify/mod.ts) writes every notice to the account's list
    before any channel sends it.
```

Two members, each with the same headings:

```markdown
---
title: Email
subtitle: delivery, the daily limit, retries and the opt-out link
infobox:
  - group: Identity
    rows:
      - { label: Channel, value: email }
      - { label: Setting, value: notify.email }
  - group: Values
    rows:
      - { label: Delivery, value: within a minute }
      - { label: Daily limit, value: 50 a person }
  - group: Rules
    rows:
      - { label: Retries, value: "3, over an hour" }
      - { label: Opting out, value: a link in every email }
---

**Email** sends each notice to the address on a person's account, set by `notify.email`.[^setting]

## Delivery

A notice leaves within a minute of the event that caused it.[^delay]

## Limits

A person receives at most 50 emails a day.[^daily] The 51st is dropped, and the account page still
lists it.[^daily]

## Failures

An email the receiving server refuses is sent again 3 times over an hour, then dropped.[^retry]

## Opting out

Every email ends with a link that stops that kind of notice by email, and no other kind.[^optout]

[^setting]: [`EmailChannel::address()`](../../../src/notify/email.ts) reads the address from
    `notify.email` on the person's account.
[^delay]: [`EMAIL_DELAY`](../../../src/notify/email.ts) holds each email at most 60 s after its event.
[^daily]: [`EMAIL_DAILY`](../../../src/notify/email.ts) caps a person at 50 a day; past it
    `EmailChannel::send()` drops the email, after `record_notice()` has listed it.
[^retry]: [`EmailChannel::retry()`](../../../src/notify/email.ts) sends a refused email again 3
    times, 20 minutes apart.
[^optout]: [`opt_out_link()`](../../../src/notify/email.ts) ends each email with a link that turns
    off its kind of notice by email.
```

```markdown
---
title: Text messages
subtitle: delivery, the daily limit and replying STOP
---

**Text messages** send each notice to the phone number on a person's account.[^setting]

## Delivery

A notice leaves within ten seconds of the event that caused it.[^delay]

## Limits

A person receives at most 10 text messages a day.[^daily] The 11th is dropped, and the account page
still lists it.[^daily]

## Failures

A text message that cannot be delivered is not sent again.[^retry]

## Opting out

Replying `STOP` ends every text message to that number.[^optout]

[^setting]: [`SmsChannel::number()`](../../../src/notify/sms.ts) reads the phone number on the
    person's account.
[^delay]: [`SMS_DELAY`](../../../src/notify/sms.ts) holds each message at most 10 s after its event.
[^daily]: [`SMS_DAILY`](../../../src/notify/sms.ts) caps a person at 10 a day; past it
    `SmsChannel::send()` drops the message, after `record_notice()` has listed it.
[^retry]: [`SmsChannel::send()`](../../../src/notify/sms.ts) reports a failed delivery and never
    sends it again.
[^optout]: [`on_reply()`](../../../src/notify/sms.ts) stops every message to a number that replies
    `STOP`.
```

Each member defines its footnotes at its foot, linking its own channel's code.

## Done badly

```markdown
# Email

## Overview

## SMTP configuration

## Bounces and other problems
```

```markdown
# Text messages

## Pricing

## Sending limits

## Unsubscribe handling

## Provider notes
```

Each page can be true, and each reads well enough alone. **Together they cannot be compared.** The email
page never says how many can be sent, the text message page never says what happens when one fails, and a
reader who found the limits on one page has to hunt for them on the other.

## Differences

**A reader who has read one member knows where everything is on the next.** Limits is the second section
on both pages, under the same word.

**Every member states the same facts.** Text messages are never sent again, and the Failures section says
so. In the failed version the fact is absent, and nothing tells a reader it was ever looked for.

**The home page compares.** One table answers "which channel is faster" and "which one retries" without
opening either page, and a channel with no row is a channel with no page.

**Headings name what a reader came for.** "SMTP configuration" is how email happens to be sent, which a
teammate finds through the footnotes. **Delivery** is what a reader of either page wants to know.

**The same fact has the same name.** "Sending limits" on one page and nothing on the other become
**Limits** on both; "Unsubscribe handling" becomes **Opting out**, the words a person uses.

**A section that does not apply to a member is left out**, never renamed into a section that does.

## Definition of done

1. Every set of pages about things of one kind lives in one folder and shares one layout.
2. The person you work for has seen each layout that rewrote existing pages.
3. Every member carries the layout's headings in its order, leaving out only those that do not apply, and
   no `##` heading of its own.
4. Every member's infobox uses the family's groups and labels.
5. The folder's `README.md` names the sections every member covers, and its table lists every member the
   product has, with values that match the member pages.
