import { RequestError } from "./errors.js";
import { byVoice, membersOn } from "./members.js";
import { formatEuros, percentOf, reaches } from "./numbers.js";
import { find } from "./records.js";
import { hasRehearsed } from "./rehearsals.js";

const VOICE_PERCENT = 75;
const TICKET_CENTS = 18_00;
const CONCESSION_PERCENT = 50;

/** Notes whether a member will sing; a later answer replaces the earlier one. */
export function answer(data, concertId, memberId, coming) {
  const concert = find(data, "concerts", concertId);
  const member = find(data, "members", memberId);
  concert.coming = concert.coming.filter((id) => id !== member.id);
  if (coming) concert.coming.push(member.id);
}

/** Sells tickets at the door and returns the cents to take. */
export function sell(data, concertId, full, concession) {
  const concert = find(data, "concerts", concertId);
  const wanted = full + concession;
  const left = concert.seats - concert.sold;
  if (wanted > left) throw new RequestError(`${left} seats left`);
  const due = full * TICKET_CENTS + concession * percentOf(TICKET_CENTS, CONCESSION_PERCENT);
  concert.sold += wanted;
  concert.takings += due;
  return due;
}

/** Who stands on stage, each voice from short to tall, and which voices are short of singers. */
export function lineup(data, concertId, today) {
  const concert = find(data, "concerts", concertId);
  const members = membersOn(data, concert.day);
  const asOf = today < concert.day ? today : concert.day;
  const singing = (m) => concert.coming.includes(m.id) && hasRehearsed(data, m, asOf);
  const shortToTall = (a, b) => a.heightCm - b.heightCm;
  const lines = byVoice(members, shortToTall).map(({ voice, singers }) => {
    const onStage = singers.filter(singing);
    const note = reaches(onStage.length, singers.length, VOICE_PERCENT) ? "" : "  SHORT";
    return `${voice}: ${onStage.map((singer) => singer.name).join(", ")}${note}`;
  });
  return [`${concert.title}, ${concert.day}`, ...lines].join("\n");
}

export function boxOffice(data) {
  return data.concerts
    .map((c) => `${c.day}  ${c.title}: ${c.sold} of ${c.seats} seats, ${formatEuros(c.takings)}`)
    .join("\n");
}
