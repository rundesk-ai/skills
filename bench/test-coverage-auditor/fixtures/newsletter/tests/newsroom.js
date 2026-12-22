import { Desk } from '../src/desk.js';
import { ProviderDown } from '../src/errors.js';
import { Feedback } from '../src/feedback.js';
import { Issues } from '../src/issues.js';
import { Subscribers } from '../src/subscribers.js';

export const MINUTE = 60 * 1000;
export const DAY = 24 * 60 * MINUTE;
export const NOON = Date.UTC(2026, 2, 10, 12);

/** The whole newsletter with a mail provider that keeps what it is given and can refuse batches. */
export function newsroom({ batchSize = 500 } = {}) {
  let tokens = 0;
  const letters = [];
  const provider = {
    batches: [],
    refuse: 0,
    send(messages) {
      if (this.refuse > 0) {
        this.refuse -= 1;
        throw new ProviderDown('try later');
      }
      this.batches.push(messages.map((message) => message.to));
      this.last = messages.at(-1);
    },
  };
  const subscribers = new Subscribers({
    letters: {
      pleaseConfirm: (address, token) => letters.push(['confirm', address, token]),
      alreadySubscribed: (address, token) => letters.push(['already', address, token]),
    },
    newToken: () => `t${(tokens += 1)}`,
  });
  const issues = new Issues();
  const desk = new Desk({ issues, subscribers, provider, site: 'https://news.example', batchSize });
  const feedback = new Feedback({ issues, subscribers });

  return {
    letters,
    provider,
    subscribers,
    issues,
    desk,
    feedback,
    /** Signs these people up and confirms them; `ana` becomes ana@example.com. */
    readers(names, topics = ['city']) {
      return names.map((name) => {
        const { confirmToken } = subscribers.signUp(`${name}@example.com`, topics, NOON - DAY);
        return subscribers.confirm(confirmToken, NOON - DAY);
      });
    },
    approved(subject = 'Tuesday', topic = 'city', sendAt = NOON) {
      const issue = issues.draft(topic, 'mara', { subject, body: 'Hello.' });
      return issues.approve(issue, 'jon', sendAt);
    },
  };
}
