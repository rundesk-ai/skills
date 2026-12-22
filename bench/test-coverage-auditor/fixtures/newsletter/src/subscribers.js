import { cleanAddress } from './addresses.js';
import { NotPossible } from './errors.js';

export const PENDING = 'pending';
export const ACTIVE = 'active';
export const LEFT = 'left';
export const UNDELIVERABLE = 'undeliverable';

const CONFIRM_DAYS = 7;
const DAY_MS = 24 * 60 * 60 * 1000;

/**
 * Everyone who ever signed up. `letters` mails single messages and `newToken` makes the secret part
 * of each link. A reader keeps one link token for good, so the links in old issues go on working.
 */
export class Subscribers {
  #byAddress = new Map();
  #letters;
  #newToken;

  constructor({ letters, newToken }) {
    this.#letters = letters;
    this.#newToken = newToken;
  }

  /** Asks a new or returning reader to confirm. A reader who is already active keeps their choices. */
  signUp(typed, topics, now) {
    const address = cleanAddress(typed);
    if (topics.length === 0) throw new NotPossible('Please choose at least one newsletter.');
    const known = this.#byAddress.get(address);
    if (known?.state === ACTIVE) {
      this.#letters.alreadySubscribed(address, known.linkToken);
      return known;
    }
    const subscriber = {
      address,
      topics: new Set(topics),
      state: PENDING,
      linkToken: known?.linkToken ?? this.#newToken(),
      confirmToken: this.#newToken(),
      askedAt: now,
      softBounces: 0,
    };
    this.#byAddress.set(address, subscriber);
    this.#letters.pleaseConfirm(address, subscriber.confirmToken);
    return subscriber;
  }

  /** Follows the link in the sign-up mail. Following it twice does no harm. */
  confirm(token, now) {
    const subscriber = this.#find((s) => s.confirmToken === token);
    if (subscriber.state === ACTIVE) return subscriber;
    if (subscriber.state !== PENDING || now - subscriber.askedAt > CONFIRM_DAYS * DAY_MS) {
      throw new NotPossible('This link has run out. Please sign up again.');
    }
    subscriber.state = ACTIVE;
    return subscriber;
  }

  /** Follows the leave link in an issue, which is counted in that issue's report. */
  leave(token, issue) {
    const subscriber = this.#find((s) => s.linkToken === token);
    if (subscriber.state !== LEFT) {
      subscriber.state = LEFT;
      issue.left += 1;
    }
    return subscriber;
  }

  /** Replaces the topics a reader gets, from the link in an issue. */
  chooseTopics(token, topics) {
    if (topics.length === 0) throw new NotPossible('To stop every newsletter, choose Leave.');
    const subscriber = this.#find((s) => s.linkToken === token);
    subscriber.topics = new Set(topics);
    return subscriber;
  }

  byAddress(address) {
    return this.#byAddress.get(address);
  }

  /** The readers an issue on this topic goes to, in the order they signed up. */
  readersOf(topic) {
    return [...this.#byAddress.values()].filter((s) => s.state === ACTIVE && s.topics.has(topic));
  }

  #find(matches) {
    const subscriber = [...this.#byAddress.values()].find(matches);
    if (!subscriber) throw new NotPossible('We do not know this link.');
    return subscriber;
  }
}
