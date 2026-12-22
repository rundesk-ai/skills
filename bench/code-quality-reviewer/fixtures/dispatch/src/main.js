import { createServer } from 'node:http';
import { setTimeout as sleep } from 'node:timers/promises';

import { handle } from './api.js';
import { assignDue } from './assign.js';
import { Board } from './board.js';
import { openDb } from './db.js';
import { tellLate } from './late.js';
import { flushTexts } from './messages.js';
import { createSms } from './sms.js';

const { DISPATCH_DB, SMS_URL, SMS_TOKEN, PORT = '8080' } = process.env;
const db = openDb(DISPATCH_DB);
const ctx = { db, board: Board.fromDb(db) };
const sms = createSms({ url: SMS_URL, token: SMS_TOKEN });

async function readJson(request) {
  let text = '';
  for await (const chunk of request.setEncoding('utf8')) text += chunk;
  return text ? JSON.parse(text) : {};
}

const server = createServer(async (request, response) => {
  let answer;
  try {
    const driverId = Number(request.headers['x-driver-id']);
    const body = await readJson(request);
    answer = handle(ctx, { method: request.method, url: request.url, driverId, body }, Date.now());
  } catch (error) {
    console.error(error);
    answer = { status: 500, body: { ok: false, reason: 'Something went wrong. Please try again.' } };
  }
  response.writeHead(answer.status, { 'content-type': 'application/json' });
  response.end(JSON.stringify(answer.body));
});
server.listen(Number(PORT));

/** Repeats `work`, starting again `ms` after it finishes. */
async function every(ms, work) {
  for (;;) {
    try {
      await work();
    } catch (error) {
      console.error(error);
    }
    await sleep(ms);
  }
}

every(30_000, () => {
  assignDue(ctx, Date.now());
  tellLate(ctx, Date.now());
});
every(30_000, () => flushTexts(db, sms, Date.now()));
