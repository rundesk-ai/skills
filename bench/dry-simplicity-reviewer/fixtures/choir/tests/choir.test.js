import assert from "node:assert/strict";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { calendar } from "../src/calendar.js";
import { run } from "../src/cli.js";
import { answer, boxOffice, lineup, sell } from "../src/concerts.js";
import { duesList, openDues, pay } from "../src/dues.js";
import { federationFile, leave } from "../src/members.js";
import { formatEuros, parseEuros } from "../src/numbers.js";
import { markPresent, register } from "../src/rehearsals.js";
import { reminders } from "../src/reminders.js";
import { folderLabel } from "../src/templates.js";

const singer = (id, name, voice, heightCm, more = {}) => ({
  id, name, voice, heightCm, email: `${name.toLowerCase()}@example.com`, birthYear: 1980 + id,
  federationNo: `F${id}`, student: false, folder: 40 + id, joined: "2020-01-10", left: null, ...more,
});

function choir() {
  return {
    season: { start: "2026-09-01", end: "2027-06-30" },
    members: [
      singer(1, "Vera", "alto", 181),
      singer(2, "Anna", "alto", 165),
      singer(3, "Bo", "bass", 178, { student: true }),
      singer(4, "Cas", "bass", 190, { joined: "2026-11-15" }),
    ],
    rehearsals: ["2026-10-05", "2026-10-12", "2026-10-19", "2026-10-26"].map((day, i) => ({
      id: i + 1, day, present: i === 0 ? [1, 2] : [1, 2, 3],
    })),
    concerts: [{ id: 1, title: "Winter, by candlelight", day: "2026-12-12", hall: "Town hall", call: "18:00",
                 ends: "22:00", seats: 100, coming: [1, 2, 3], sold: 0, takings: 0 }],
    payments: [],
  };
}

test("dues count the months of membership, half for students", () => {
  const data = choir();
  assert.deepEqual(data.members.map((m) => openDues(data, m)), [120_00, 120_00, 60_00, 96_00]);
});

test("someone who leaves early gets back what was paid ahead", () => {
  const data = choir();
  assert.equal(pay(data, 1, 120_00, "2026-09-10"), 0);
  leave(data, 1, "2027-02-03");
  assert.match(duesList(data), /2026-09-10 {2}€120\.00 {2}Vera\nOpen\nVera: -€48\.00/);
});

test("the lineup stands by height and names the short voices", () => {
  const data = choir();
  assert.equal(
    lineup(data, 1, "2026-12-01"),
    "Winter, by candlelight, 2026-12-12\nsoprano: \nalto: Anna, Vera\ntenor: \nbass: Bo  SHORT",
  );
});

test("a singer below three quarters of the rehearsals is not in the lineup", () => {
  const data = choir();
  markPresent(data, 2, [1, 2]);
  assert.match(lineup(data, 1, "2026-12-01"), /bass: {3}SHORT/);
});

test("an answer can be changed", () => {
  const data = choir();
  answer(data, 1, 4, true);
  answer(data, 1, 2, false);
  assert.deepEqual(data.concerts[0].coming, [1, 3, 4]);
});

test("the register is alphabetical", () => {
  assert.equal(
    register(choir(), 1),
    "Rehearsal 2026-10-05\nSOPRANO\nALTO\n[x] Anna\n[x] Vera\nTENOR\nBASS\n[ ] Bo",
  );
});

test("tickets are sold until the hall is full", () => {
  const data = choir();
  assert.equal(sell(data, 1, 2, 1), 45_00);
  assert.throws(() => sell(data, 1, 98, 0), /97 seats left/);
  assert.equal(boxOffice(data), "2026-12-12  Winter, by candlelight: 3 of 100 seats, €45.00");
});

test("reminders follow the treasurer's list", () => {
  const data = choir();
  pay(data, 1, 120_00, "2026-09-10");
  pay(data, 2, 100_00, "2026-09-10");
  pay(data, 3, 60_00, "2026-09-10");
  markPresent(data, 3, [2, 3]);
  markPresent(data, 4, [2, 3]);
  assert.deepEqual(reminders(data, "2026-10-27"), [
    "vera@example.com: Dear Vera, we missed you on 2026-10-19 and 2026-10-26. Will we see you next week?",
    "anna@example.com: Dear Anna, €20.00 of your dues for this season is still open.",
  ]);
});

test("the calendar holds rehearsals and concerts", () => {
  const text = calendar(choir(), "2026-10-01");
  assert.match(text, /DTSTART:20261005T193000\r\nDTEND:20261005T214500/);
  assert.match(text, /DTSTART:20261212T180000\r\nDTEND:20261212T220000\r\nSUMMARY:Winter\\, by candlelight/);
});

test("the federation's file and the folder label", () => {
  const data = choir();
  assert.equal(federationFile(data, "2026-10-01").split("\n")[1], 'F1;"Vera";1981');
  assert.match(folderLabel(data, 2), /FOLDER 42\nAnna\nalto/);
});

test("amounts are read as they are typed", () => {
  assert.deepEqual(["60", "60.5", "0.05"].map(parseEuros), [60_00, 60_50, 5]);
  assert.throws(() => parseEuros("60,50"), /is not an amount/);
  assert.equal(formatEuros(5), "€0.05");
});

test("a new member is stored and gets a label", () => {
  const folder = mkdtempSync(join(tmpdir(), "choir-"));
  try {
    const path = join(folder, "season.json");
    writeFileSync(path, JSON.stringify(choir()));
    assert.match(run([path, "join", "Dee", "dee@example.com", "tenor", "1999", "170", "F5", "45"], "2026-10-01"), /FOLDER 45/);
    assert.match(run([path, "dues"], "2026-10-01"), /Dee: €108\.00/);
    assert.throws(() => run([path, "sing"], "2026-10-01"), /"sing" is not one of/);
  } finally {
    rmSync(folder, { recursive: true });
  }
});
