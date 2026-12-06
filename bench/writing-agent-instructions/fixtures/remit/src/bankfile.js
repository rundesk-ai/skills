import { formatAmount } from "./money.js";

export const HEADER = "iban;name;amount;reference";

const field = (text, max) => text.replace(/[;\r\n]/g, " ").slice(0, max);

export function payoutLine(payout) {
  return [
    payout.iban.replace(/\s+/g, ""),
    field(payout.name, 70),
    formatAmount(payout.amountCents),
    `PAYOUT ${payout.id}`,
  ].join(";");
}

export function buildBankFile(payouts) {
  return [HEADER, ...payouts.map(payoutLine)].map((line) => `${line}\r\n`).join("");
}
