import { board, memberCard } from "./board.js";
import { bookShelves, cancelBooking, collect } from "./bookings.js";
import { PROGRAMS, addCredits } from "./credits.js";
import { DeskError } from "./errors.js";
import { callOff, light, planFiring, unload } from "./firings.js";
import { orderList, pour, refill } from "./glazes.js";
import { KILNS } from "./kilns.js";
import { shelfLabel } from "./labels.js";
import { noticesFor } from "./notices.js";
import { find } from "./records.js";
import { weeklyReport } from "./report.js";
import { createStorage } from "./storage.js";

function count(text) {
  const number = Number(text);
  if (!Number.isInteger(number) || number < 1) throw new DeskError(`"${text}" is not a count`);
  return number;
}

function isoDay(text) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) throw new DeskError(`"${text}" is not a day like 2026-06-08`);
  return text;
}

function oneOf(names, text) {
  if (!names.includes(text)) throw new DeskError(`"${text}" is not one of ${names.join(", ")}`);
  return text;
}

const commands = {
  buy(data, [member, amount], today) {
    const { id: memberId } = find(data, "members", count(member));
    addCredits(data, { memberId, amount: count(amount), reason: "bought", day: today });
    return memberCard(data, memberId);
  },
  plan(data, [kiln, program, day]) {
    const firing = planFiring(data, {
      kiln: oneOf(Object.keys(KILNS), kiln),
      program: oneOf(PROGRAMS, program),
      day: isoDay(day),
    });
    return `firing ${firing.id} planned`;
  },
  book(data, [member, firing, shelves, glaze], today) {
    const request = { memberId: count(member), firingId: count(firing), shelves: count(shelves), glaze, today };
    return shelfLabel(data, bookShelves(data, request).id);
  },
  cancel(data, [booking], today) {
    cancelBooking(data, count(booking), today);
    return `booking ${booking} cancelled`;
  },
  light(data, [firing]) {
    light(data, count(firing));
    return `firing ${firing} lit`;
  },
  unload(data, [firing], today) {
    return noticesFor(data, "fired", unload(data, count(firing), today)).join("\n");
  },
  "call-off"(data, [firing], today) {
    return noticesFor(data, "calledOff", callOff(data, count(firing), today)).join("\n");
  },
  collect(data, [booking]) {
    collect(data, count(booking));
    return `booking ${booking} collected`;
  },
  pour(data, [glaze, litres]) {
    pour(data, glaze, count(litres));
    return `${data.glazes[glaze]} l of ${glaze} left`;
  },
  refill(data, [glaze]) {
    refill(data, glaze);
    return `${glaze} is full`;
  },
  label: (data, [booking]) => shelfLabel(data, count(booking)),
  member: (data, [member]) => memberCard(data, count(member)),
  board: (data, _args, today) => board(data, today),
  report: (data, _args, today) => weeklyReport(data, today),
  "order-list": (data) => orderList(data),
};

/** Runs one command on the data file and returns what to print. */
export function run([path, command, ...args], today) {
  const storage = createStorage("file", { path });
  const data = storage.load();
  const output = commands[oneOf(Object.keys(commands), command)](data, args, today);
  storage.save(data);
  return output;
}

if (import.meta.main) {
  const today = new Date().toLocaleDateString("sv-SE");
  try {
    console.log(run(process.argv.slice(2), today));
  } catch (error) {
    if (!(error instanceof DeskError)) throw error;
    console.error(error.message);
    process.exitCode = 1;
  }
}
