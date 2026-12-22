import { NotPossible } from './errors.js';

export const DRAFT = 'draft';
export const APPROVED = 'approved';
export const SENDING = 'sending';
export const SENT = 'sent';
export const CANCELED = 'canceled';

/** The issues of every topic, from the first draft to the archive. */
export class Issues {
  #issues = [];

  draft(topic, author, { subject, body }) {
    const issue = {
      id: this.#issues.length + 1,
      topic,
      author,
      subject,
      body,
      state: DRAFT,
      sendAt: null,
      sentAt: null,
      queue: [],
      next: 0,
      sent: 0,
      delivered: 0,
      bounced: 0,
      complaints: 0,
      left: 0,
    };
    this.#issues.push(issue);
    return issue;
  }

  /** Changes the text, by any editor, who then needs someone else's approval. */
  edit(issue, editor, { subject = issue.subject, body = issue.body }) {
    this.#notYetSending(issue);
    Object.assign(issue, { subject, body, author: editor, state: DRAFT, sendAt: null });
    return issue;
  }

  approve(issue, editor, sendAt) {
    if (issue.state !== DRAFT) throw new NotPossible(`This issue is already ${issue.state}.`);
    if (editor === issue.author) throw new NotPossible('Another editor has to approve this issue.');
    if (!issue.subject.trim() || !issue.body.trim()) {
      throw new NotPossible('An issue needs a subject and a text.');
    }
    Object.assign(issue, { state: APPROVED, sendAt });
    return issue;
  }

  cancel(issue) {
    this.#notYetSending(issue);
    issue.state = CANCELED;
    return issue;
  }

  /** Approved issues whose time has come. */
  due(now) {
    return this.#issues.filter((issue) => issue.state === APPROVED && issue.sendAt <= now);
  }

  sending() {
    return this.#issues.filter((issue) => issue.state === SENDING);
  }

  sent() {
    return this.#issues.filter((issue) => issue.state === SENT);
  }

  byId(id) {
    return this.#issues.find((issue) => issue.id === id);
  }

  #notYetSending(issue) {
    if (issue.state !== DRAFT && issue.state !== APPROVED) {
      throw new NotPossible(`This issue is already ${issue.state}.`);
    }
  }
}
