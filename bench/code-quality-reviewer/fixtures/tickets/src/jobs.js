import { GatewayTimeout } from "./gateway.js";
import { sendTickets, settleOrders } from "./orders.js";
import { refundCancelledShows, sendRefunds } from "./refunds.js";

/** The mail service is down and took nothing. */
export class MailDown extends Error {}

/**
 * Everything the theater owes its customers, done or tried again. A service that is down stops its
 * own step only, and the next run carries on from there.
 */
export async function runJobs(db, { gateway, mailer, log }, now) {
  await step(log, () => settleOrders(db, gateway, now));
  refundCancelledShows(db); // after settleOrders, which may have found an order paid
  await step(log, () => sendRefunds(db, gateway, now));
  await step(log, () => sendTickets(db, mailer, now));
}

async function step(log, work) {
  try {
    await work();
  } catch (error) {
    if (!(error instanceof GatewayTimeout || error instanceof MailDown)) throw error;
    log(`Stopped early, trying again next run: ${error.constructor.name}`);
  }
}
