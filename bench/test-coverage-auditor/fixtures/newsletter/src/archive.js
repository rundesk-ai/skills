const PAGE_SIZE = 10;

/** One page of a topic's past issues for the website, the newest first. Pages count from 1. */
export function archivePage(issues, topic, page) {
  const past = issues
    .sent()
    .filter((issue) => issue.topic === topic)
    .sort((a, b) => b.sentAt - a.sentAt);
  const start = (page - 1) * PAGE_SIZE;
  return {
    issues: past.slice(start, start + PAGE_SIZE).map(({ id, subject, sentAt }) => ({
      id,
      subject,
      sentAt,
    })),
    hasOlder: past.length > start + PAGE_SIZE,
  };
}
