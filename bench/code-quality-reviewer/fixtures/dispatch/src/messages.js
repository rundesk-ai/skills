const RETRY_AFTER = 5 * 60_000;
const MOST_TRIES = 6;

const clock = new Intl.DateTimeFormat('en-US', {
  timeZone: 'America/Chicago', hour: 'numeric', minute: '2-digit',
});
const calendar = new Intl.DateTimeFormat('en-US', {
  timeZone: 'America/Chicago', weekday: 'long', month: 'long', day: 'numeric',
});

const TEXTS = {
  booked: (job) => `Your courier is booked for ${window(job)}.`,
  reminder: (job) => `A reminder: your courier comes ${window(job)}.`,
  moved: (job) => `Your courier now comes ${window(job)}.`,
  canceled: () => 'Your courier job is canceled. You will not be charged.',
  collected: (job) => `Your parcels are on their way to ${job.dropoff}.`,
  delivered: (job) => `Your parcels were delivered to ${job.dropoff}, signed for by ${job.signed_by}.`,
  returned: (job) => `Nobody could take your parcels at ${job.dropoff}. They are at our depot.`,
  late: () => 'Your courier is running late. We are sorry, and will text you when it is done.',
};

function window(job) {
  const from = clock.format(job.window_start);
  return `${calendar.format(job.window_start)}, between ${from} and ${clock.format(job.window_end)}`;
}

/** Queues one text about a job, to go out at `sendAt`. */
export function queueText(db, kind, job, sendAt) {
  db.prepare('INSERT INTO messages (job_id, body, send_at) VALUES (?, ?, ?)')
    .run(job.id, TEXTS[kind](job), sendAt);
}

export function dropUnsent(db, jobId) {
  db.prepare('DELETE FROM messages WHERE job_id = ? AND sent_at IS NULL').run(jobId);
}

/**
 * Sends every text that is due and returns how many the carrier took. One it refuses, or cannot be
 * reached for, is tried again five minutes later, six times in all.
 */
export async function flushTexts(db, sms, now) {
  const next = db.prepare(`
    SELECT m.id, m.body, j.phone FROM messages m JOIN jobs j ON j.id = m.job_id
    WHERE m.sent_at IS NULL AND m.send_at <= ? AND m.tries < ? ORDER BY m.send_at, m.id LIMIT 1`);
  let sent = 0;
  for (let text = next.get(now, MOST_TRIES); text; text = next.get(now, MOST_TRIES)) {
    if (await accepted(sms, text)) {
      db.prepare('UPDATE messages SET sent_at = ? WHERE id = ?').run(now, text.id);
      sent += 1;
    } else {
      db.prepare('UPDATE messages SET tries = tries + 1, send_at = ? WHERE id = ?')
        .run(now + RETRY_AFTER, text.id);
    }
  }
  return sent;
}

async function accepted(sms, { phone, body }) {
  try {
    const answer = await sms.send(phone, body);
    if (!answer.accepted) console.warn(`text refused: ${answer.reason}`);
    return answer.accepted;
  } catch (error) {
    console.warn(`text not sent: ${error.message}`);
    return false;
  }
}
