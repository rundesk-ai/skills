const REHEARSAL = { from: "19:30", to: "21:45", place: "Parish hall" };

const icsTime = (day, time) => `${day}T${time}00`.replace(/[-:]/g, "");
const icsText = (text) => text.replace(/[\\;,]/g, "\\$&");

function event({ uid, day, from, to, title, place }, stamp) {
  return [
    "BEGIN:VEVENT",
    `UID:${uid}@choir.example`,
    `DTSTAMP:${stamp}`,
    `DTSTART:${icsTime(day, from)}`,
    `DTEND:${icsTime(day, to)}`,
    `SUMMARY:${icsText(title)}`,
    `LOCATION:${icsText(place)}`,
    "END:VEVENT",
  ];
}

/** The season as an iCalendar file the singers' phones subscribe to. Concerts start at the call. */
export function calendar(data, today) {
  const rehearsals = data.rehearsals.map((r) => ({
    uid: `rehearsal-${r.id}`,
    day: r.day,
    title: "Choir rehearsal",
    ...REHEARSAL,
  }));
  const concerts = data.concerts.map((c) => ({
    uid: `concert-${c.id}`,
    day: c.day,
    title: c.title,
    from: c.call,
    to: c.ends,
    place: c.hall,
  }));
  const stamp = `${icsTime(today, "00:00")}Z`;
  return [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//choir//season//EN",
    ...[...rehearsals, ...concerts].flatMap((entry) => event(entry, stamp)),
    "END:VCALENDAR",
  ].join("\r\n");
}
