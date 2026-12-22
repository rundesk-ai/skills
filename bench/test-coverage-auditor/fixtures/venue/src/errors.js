/** Something the hirer can put right; the message is shown on the form. */
export class NotPossible extends Error {}

/** Thrown by the card terminal when the bank refuses a payment. No money has moved. */
export class CardDeclined extends Error {}

/** Thrown by the mail client when the service cannot be reached. */
export class MailDown extends Error {}
