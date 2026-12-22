import { MailDown } from './errors.js';

/** Sends letters in the order they were written, keeping those the mail service would not take. */
export class Outbox {
  #mail;
  #waiting = [];

  constructor(mail) {
    this.#mail = mail;
  }

  write(to, text) {
    this.#waiting.push({ to, text });
    this.flush();
  }

  flush() {
    while (this.#waiting.length > 0) {
      const [{ to, text }] = this.#waiting;
      try {
        this.#mail.send(to, text);
      } catch (error) {
        if (error instanceof MailDown) return;
        throw error;
      }
      this.#waiting.shift();
    }
  }
}
