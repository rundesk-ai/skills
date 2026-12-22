import { readFileSync, renameSync, writeFileSync } from "node:fs";
import { calendar } from "./calendar.js";
import { answer, boxOffice, lineup, sell } from "./concerts.js";
import { duesList, pay } from "./dues.js";
import { RequestError } from "./errors.js";
import { VOICES, federationFile, leave } from "./members.js";
import { formatEuros, parseEuros } from "./numbers.js";
import { add } from "./records.js";
import { markPresent, register } from "./rehearsals.js";
import { reminders } from "./reminders.js";
import { folderLabel } from "./templates.js";

function matching(pattern, text, meaning) {
  if (!pattern.test(text)) throw new RequestError(`"${text}" is not ${meaning}`);
  return text;
}

const whole = (text) => Number(matching(/^\d+$/, text, "a number"));
const isoDay = (text) => matching(/^\d{4}-\d{2}-\d{2}$/, text, "a day like 2026-10-05");
const clock = (text) => matching(/^\d{2}:\d{2}$/, text, "a time like 19:30");

function oneOf(names, text) {
  if (!names.includes(text)) throw new RequestError(`"${text}" is not one of ${names.join(", ")}`);
  return text;
}

const commands = {
  join(data, [name, email, voice, birthYear, heightCm, federationNo, folder, status], today) {
    const member = add(data, "members", {
      name,
      email,
      voice: oneOf(VOICES, voice),
      birthYear: whole(birthYear),
      heightCm: whole(heightCm),
      federationNo,
      student: oneOf(["full", "student"], status ?? "full") === "student",
      folder: whole(folder),
      joined: today,
      left: null,
    });
    return folderLabel(data, member.id);
  },
  leave(data, [member], today) {
    leave(data, whole(member), today);
    return duesList(data);
  },
  pay(data, [member, amount], today) {
    return `${formatEuros(pay(data, whole(member), parseEuros(amount), today))} open`;
  },
  rehearsal(data, [day]) {
    return register(data, add(data, "rehearsals", { day: isoDay(day), present: [] }).id);
  },
  present(data, [rehearsal, ...members]) {
    markPresent(data, whole(rehearsal), members.map(whole));
    return register(data, whole(rehearsal));
  },
  concert(data, [title, day, hall, call, ends, seats]) {
    const plan = { title, day: isoDay(day), hall, call: clock(call), ends: clock(ends), seats: whole(seats) };
    add(data, "concerts", { ...plan, coming: [], sold: 0, takings: 0 });
    return boxOffice(data);
  },
  answer(data, [concert, member, reply], today) {
    answer(data, whole(concert), whole(member), oneOf(["yes", "no"], reply) === "yes");
    return lineup(data, whole(concert), today);
  },
  sell(data, [concert, full, concession = "0"]) {
    return `${formatEuros(sell(data, whole(concert), whole(full), whole(concession)))} to pay`;
  },
  lineup: (data, [concert], today) => lineup(data, whole(concert), today),
  label: (data, [member]) => folderLabel(data, whole(member)),
  dues: (data) => duesList(data),
  "box-office": (data) => boxOffice(data),
  reminders: (data, _args, today) => reminders(data, today).join("\n"),
  calendar: (data, _args, today) => calendar(data, today),
  federation: (data, _args, today) => federationFile(data, today),
};

/** Runs one command on the data file and returns what to print. */
export function run([path, command, ...args], today) {
  const data = JSON.parse(readFileSync(path, "utf8"));
  const output = commands[oneOf(Object.keys(commands), command)](data, args, today);
  // Written next to the file first, so an interrupted run cannot leave half a season.
  writeFileSync(`${path}.next`, JSON.stringify(data, null, 1));
  renameSync(`${path}.next`, path);
  return output;
}

if (import.meta.main) {
  try {
    console.log(run(process.argv.slice(2), new Date().toLocaleDateString("sv-SE")));
  } catch (error) {
    if (!(error instanceof RequestError)) throw error;
    console.error(error.message);
    process.exitCode = 1;
  }
}
