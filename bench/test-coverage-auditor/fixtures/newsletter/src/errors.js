/** Something the reader or editor can put right; the message is shown to them. */
export class NotPossible extends Error {}

/** Thrown by the mail provider's client when a whole batch is refused. Nobody in it was mailed. */
export class ProviderDown extends Error {}
