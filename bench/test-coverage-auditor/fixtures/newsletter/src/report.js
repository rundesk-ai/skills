function percent(part, whole) {
  return whole === 0 ? 0 : Math.round((part / whole) * 1000) / 10;
}

/** What the editors read after an issue has gone out. */
export function report(issue) {
  return {
    subject: issue.subject,
    sent: issue.sent,
    deliveredPercent: percent(issue.delivered, issue.sent),
    bouncedPercent: percent(issue.bounced, issue.sent),
    complaints: issue.complaints,
    left: issue.left,
  };
}
