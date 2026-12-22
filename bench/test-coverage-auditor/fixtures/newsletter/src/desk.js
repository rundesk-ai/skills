import { ProviderDown } from './errors.js';
import { SENDING, SENT } from './issues.js';
import { render } from './render.js';
import { ACTIVE } from './subscribers.js';

const BATCH_SIZE = 500;

/** Sends approved issues, one batch of each at every tick. */
export class Desk {
  #issues;
  #provider;
  #subscribers;
  #site;
  #batchSize;

  constructor({ issues, subscribers, provider, site, batchSize = BATCH_SIZE }) {
    this.#issues = issues;
    this.#subscribers = subscribers;
    this.#provider = provider;
    this.#site = site;
    this.#batchSize = batchSize;
  }

  tick(now) {
    for (const issue of this.#issues.due(now)) {
      issue.state = SENDING;
      issue.queue = this.#subscribers.readersOf(issue.topic);
    }
    for (const issue of this.#issues.sending()) this.#sendBatch(issue, now);
  }

  /**
   * Mails the next readers in the queue. A refused batch stays at the front of the queue, so the
   * next tick tries it again. The queue is made when sending starts, so each batch leaves out
   * readers who are no longer active.
   */
  #sendBatch(issue, now) {
    const batch = issue.queue.slice(issue.next, issue.next + this.#batchSize);
    const readers = batch.filter((subscriber) => subscriber.state === ACTIVE);
    if (readers.length > 0) {
      try {
        this.#provider.send(readers.map((reader) => render(issue, reader, this.#site)));
      } catch (error) {
        if (error instanceof ProviderDown) return;
        throw error;
      }
    }
    issue.sent += readers.length;
    issue.next += batch.length;
    if (issue.next >= issue.queue.length) {
      issue.state = SENT;
      issue.sentAt = now;
    }
  }
}
