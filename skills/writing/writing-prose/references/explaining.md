# Explaining

Read this when the piece explains or describes something: how a system works, what happened in an
incident, what the data shows, what a product or feature is, to a reader who could not see it
themselves. Copy, a guide's or doc page's opening, and an argument are not explanations; their own
rules in the skill come first.

## Explain what you saw, from where you stood

A person explaining something has looked at it, and the explanation shows it: they stand
somewhere, start where the reader will start, say which part matters and which is plumbing, mention
the odd thing they noticed, and say how sure they are. An explanation from nowhere fails: every part
of the subject sits at the same distance, with the same weight and the same confidence, and the
specifics that would show someone looked are smoothed into statements true of any system ("a
robust queue-based architecture that ensures reliable delivery"). Each sentence is true, and the
reader still can't picture the thing, because nothing tells them where to look or what it adds up
to.

- **Stand in one place and follow one case through.** Pick the spot the reader will stand in (the
  customer clicking the button, one request arriving, the operator paged at 2 a.m., one invoice
  from creation to payment) and tell what happens from there, in the order it happens. A list of
  the parts, each described on its own, leaves the reader to assemble the machine.
- **Show the mechanism, not its label.** "It uses a retry queue for reliability" names a part; "if
  the mail server is down, the email waits and is tried again after one, five and fifteen minutes"
  shows what happens. When you can only name the parts, you have not yet seen how it works; read
  further before you write.
- **Say what matters and what is detail.** "Most of this is plumbing; the line that decides your
  bill is the rounding rule." An inventory at even weight hands the sorting to the reader, who knows
  least about what to keep.
- **Say what you noticed, and how sure you are.** The case that breaks, the default that surprises,
  the step people get wrong, the place you would check first: these are why the reader asked you
  instead of reading it themselves. State what you saw plainly, mark what you inferred as inference
  ("probably the captcha: the drop starts the morning it shipped"), and say what you did not check.
  Even confidence on every sentence is as false as a hedge on every sentence.
  How often something happens ("the most common cause", "usually a typo") is a count: claim it only
  when you counted, or the person told you.
- **Tie the new thing to one the reader knows,** with one comparison that holds, and say where it
  stops holding. Three decorative analogies explain nothing.

## Order of an explanation

Give the main finding first, then one case followed through from where the reader stands, then what
to do or check. When improving a draft that lists parts at even weight, rebuild it around one case
followed through, with the main thing first.

## Check it

Can you say where the writer stood, what they call the main thing, and one specific only someone who
looked would know? If not, it is an inventory from nowhere: pick the spot, follow one case through,
and mark what matters. Then cut any experience, anecdote or reaction nobody had.

## Example

> Draft, from nowhere: The upload pipeline is a robust, queue-based system designed to handle
> images efficiently. When a file is uploaded, it is stored in object storage and a processing job
> is enqueued. Workers consume jobs from the queue and generate thumbnails in multiple sizes. The
> system includes retry logic to ensure reliability, and failed jobs are moved to a dead-letter
> queue for further inspection. Overall, this architecture provides scalability and fault
> tolerance.

> Rewrite, from where the reader will stand: When a customer drops a photo on the page, it's saved
> at once and shows in their upload list, but the gallery waits for thumbnails. A worker picks up
> the photo a few seconds later and makes the three sizes the gallery uses.
>
> The part that causes tickets is what happens when that worker fails. It tries twice more, then
> parks the photo in the failed queue, and nothing tells the customer: the photo is in their upload
> list and never reaches the gallery. So when someone writes in about a missing photo, look in the
> failed queue first. Every failed job I opened there was an iPhone HEIC file, which the thumbnailer
> can't read, though I only checked last week's.

The rewrite stands where the customer drops the photo, then where the support teammate reads the
ticket; marks the silent failure as the part that matters; shows what happens instead of naming
"retry logic"; and gives a specific only someone who looked would know, with how far they looked.
The figures are illustrative; in real work they come from your context.
