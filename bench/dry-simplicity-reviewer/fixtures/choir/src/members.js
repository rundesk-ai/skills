import { RequestError } from "./errors.js";
import { find } from "./records.js";

export const VOICES = ["soprano", "alto", "tenor", "bass"];

export function membersOn(data, day) {
  return data.members.filter((m) => m.joined <= day && (m.left === null || m.left >= day));
}

/** Splits singers into the four voices, in score order; `order` compares two within a voice. */
export function byVoice(singers, order) {
  return VOICES.map((voice) => ({
    voice,
    singers: singers.filter((singer) => singer.voice === voice).sort(order),
  }));
}

export function leave(data, memberId, day) {
  const member = find(data, "members", memberId);
  if (member.left !== null) throw new RequestError(`${member.name} left on ${member.left}`);
  member.left = day;
}

/** The federation's yearly import: one line for each singer it insures. */
export function federationFile(data, today) {
  const rows = membersOn(data, today).map((m) =>
    [m.federationNo, `"${m.name.replaceAll('"', '""')}"`, m.birthYear].join(";"),
  );
  return ["member_no;name;birth_year", ...rows].join("\n");
}
