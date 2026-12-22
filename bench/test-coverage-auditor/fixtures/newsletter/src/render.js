const ENTITIES = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' };

function escape(text) {
  return text.replace(/[&<>"]/g, (character) => ENTITIES[character]);
}

/** One reader's copy of an issue. A blank line in the body starts a paragraph. */
export function render(issue, subscriber, site) {
  const leave = `${site}/leave/${issue.id}/${subscriber.linkToken}`;
  const paragraphs = issue.body
    .trim()
    .split(/\n\s*\n/)
    .map((paragraph) => `<p>${escape(paragraph.trim())}</p>`);
  return {
    to: subscriber.address,
    subject: issue.subject,
    headers: { 'List-Unsubscribe': `<${leave}>` },
    html: [
      `<h1>${escape(issue.subject)}</h1>`,
      ...paragraphs,
      `<p><a href="${site}/topics/${subscriber.linkToken}">Choose newsletters</a> `
        + `<a href="${leave}">Leave</a></p>`,
    ].join('\n'),
  };
}
