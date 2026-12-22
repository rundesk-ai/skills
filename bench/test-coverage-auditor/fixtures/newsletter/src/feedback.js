import { LEFT, UNDELIVERABLE } from './subscribers.js';

const SOFT_BOUNCE_LIMIT = 3;

/** Applies what the mail provider reports about each message, minutes to hours after it was sent. */
export class Feedback {
  #issues;
  #subscribers;

  constructor({ issues, subscribers }) {
    this.#issues = issues;
    this.#subscribers = subscribers;
  }

  receive({ type, address, issueId }) {
    const subscriber = this.#subscribers.byAddress(address);
    const issue = this.#issues.byId(issueId);
    switch (type) {
      case 'delivered':
        issue.delivered += 1;
        subscriber.softBounces = 0;
        break;
      case 'soft-bounce':
        issue.bounced += 1;
        subscriber.softBounces += 1;
        if (subscriber.softBounces >= SOFT_BOUNCE_LIMIT) subscriber.state = UNDELIVERABLE;
        break;
      case 'hard-bounce':
        issue.bounced += 1;
        subscriber.state = UNDELIVERABLE;
        break;
      case 'complaint':
        issue.complaints += 1;
        subscriber.state = LEFT;
        break;
    }
  }
}
