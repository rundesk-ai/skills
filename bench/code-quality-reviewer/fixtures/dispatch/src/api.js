import { bookJob, cancelJob, reschedule } from './bookings.js';
import { getJob } from './db.js';
import { dayReport, driverReport } from './report.js';
import { bringBack, collect, deliver, round } from './rounds.js';
import { endShift, startShift } from './shifts.js';

const ROUTES = [
  ['POST', /^\/jobs$/, (ctx, { body, now }) => bookJob(ctx, body, now)],
  ['PUT', /^\/jobs\/(\d+)\/window$/, (ctx, { id, body, now }) => reschedule(ctx, id, body, now)],
  ['POST', /^\/jobs\/(\d+)\/cancel$/, (ctx, { id, now }) => cancelJob(ctx, id, now)],
  ['POST', /^\/driver\/shift$/, (ctx, { driverId }) => startShift(ctx, driverId)],
  ['DELETE', /^\/driver\/shift$/, (ctx, { driverId, now }) => endShift(ctx, driverId, now)],
  ['GET', /^\/driver\/round$/, (ctx, { driverId }) => ({ ok: true, jobs: round(ctx, driverId) })],
  ['POST', /^\/driver\/jobs\/(\d+)\/collected$/, own((ctx, { id, now }) => collect(ctx, id, now))],
  ['POST', /^\/driver\/jobs\/(\d+)\/returned$/, own((ctx, { id, now }) => bringBack(ctx, id, now))],
  ['POST', /^\/driver\/jobs\/(\d+)\/delivered$/,
    own((ctx, { id, body, now }) => deliver(ctx, id, body.signedBy, now))],
  ['GET', /^\/reports\/day$/, (ctx, { query }) => {
    const span = [Number(query.get('from')), Number(query.get('until'))];
    return { ok: true, day: dayReport(ctx, ...span), drivers: driverReport(ctx, ...span) };
  }],
];

/** Lets a driver change only the jobs on their own round. */
function own(handler) {
  return (ctx, request) => {
    if (getJob(ctx.db, request.id)?.driver_id !== request.driverId) {
      return { ok: false, reason: `Job ${request.id} is not on your round.` };
    }
    return handler(ctx, request);
  };
}

/** Answers one request: 200 when it was done, 409 with a reason when it was refused. */
export function handle(ctx, { method, url, driverId, body }, now) {
  const { pathname, searchParams } = new URL(url, 'http://dispatch');
  for (const [verb, pattern, handler] of ROUTES) {
    const match = verb === method && pattern.exec(pathname);
    if (!match) continue;
    const request = { id: Number(match[1]), driverId, body, query: searchParams, now };
    const result = handler(ctx, request);
    return { status: result.ok ? 200 : 409, body: result };
  }
  return { status: 404, body: { ok: false, reason: 'Not found.' } };
}
