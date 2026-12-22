import { byVoice, membersOn } from "./members.js";
import { reaches } from "./numbers.js";
import { find } from "./records.js";

const ATTENDANCE_PERCENT = 75;

/** The rehearsals held before `day` that a member could have come to, oldest first. */
export function rehearsalsFor(data, member, day) {
  return data.rehearsals
    .filter((rehearsal) => rehearsal.day >= member.joined && rehearsal.day < day)
    .sort((a, b) => a.day.localeCompare(b.day));
}

/** Copies a filled-in sheet; entering it again replaces what was noted before. */
export function markPresent(data, rehearsalId, memberIds) {
  const rehearsal = find(data, "rehearsals", rehearsalId);
  rehearsal.present = memberIds.map((id) => find(data, "members", id).id);
}

/** Whether a singer came to enough rehearsals before `day`; someone who joined after the last one did. */
export function hasRehearsed(data, member, day) {
  const held = rehearsalsFor(data, member, day);
  const attended = held.filter((rehearsal) => rehearsal.present.includes(member.id));
  return reaches(attended.length, held.length, ATTENDANCE_PERCENT);
}

/** The sheet that goes round at a rehearsal: names in alphabetical order, to find one's own. */
export function register(data, rehearsalId) {
  const { day, present } = find(data, "rehearsals", rehearsalId);
  const alphabetical = (a, b) => a.name.localeCompare(b.name);
  const lines = byVoice(membersOn(data, day), alphabetical).flatMap(({ voice, singers }) => [
    voice.toUpperCase(),
    ...singers.map((singer) => `[${present.includes(singer.id) ? "x" : " "}] ${singer.name}`),
  ]);
  return [`Rehearsal ${day}`, ...lines].join("\n");
}
