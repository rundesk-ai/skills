import { formatEuros, percentOf } from "./numbers.js";
import { find } from "./records.js";

const MONTH_CENTS = 12_00;
const STUDENT_PERCENT = 50;

function monthNumber(day) {
  const [year, month] = day.split("-").map(Number);
  return year * 12 + month;
}

function duesFor(data, member) {
  const { start, end } = data.season;
  const from = member.joined > start ? member.joined : start;
  const until = member.left && member.left < end ? member.left : end;
  const months = from <= until ? monthNumber(until) - monthNumber(from) + 1 : 0;
  return months * (member.student ? percentOf(MONTH_CENTS, STUDENT_PERCENT) : MONTH_CENTS);
}

/** What a member still has to pay; negative when we owe them, as after leaving early. */
export function openDues(data, member) {
  const paid = data.payments
    .filter((payment) => payment.memberId === member.id)
    .reduce((sum, payment) => sum + payment.cents, 0);
  return duesFor(data, member) - paid;
}

export function pay(data, memberId, cents, day) {
  const member = find(data, "members", memberId);
  data.payments.push({ memberId: member.id, cents, day });
  return openDues(data, member);
}

/** The treasurer's list: every payment by day, then what each member has open. */
export function duesList(data) {
  const nameOf = (id) => find(data, "members", id).name;
  const paid = data.payments.map((p) => `${p.day}  ${formatEuros(p.cents)}  ${nameOf(p.memberId)}`);
  const open = data.members
    .map((member) => ({ name: member.name, cents: openDues(data, member) }))
    .filter(({ cents }) => cents !== 0)
    .map(({ name, cents }) => `${name}: ${formatEuros(cents)}`);
  return ["Paid", ...paid, "Open", ...open].join("\n");
}
