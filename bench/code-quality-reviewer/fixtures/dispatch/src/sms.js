/** The carrier's client. `send` resolves to `{ accepted, reason }` and rejects when it is down. */
export function createSms({ url, token }) {
  return {
    async send(phone, body) {
      const response = await fetch(url, {
        method: 'POST',
        headers: { 'content-type': 'application/json', authorization: `Bearer ${token}` },
        body: JSON.stringify({ to: phone, text: body }),
        signal: AbortSignal.timeout(10_000),
      });
      if (response.status >= 500) throw new Error(`carrier answered ${response.status}`);
      return response.ok
        ? { accepted: true }
        : { accepted: false, reason: `carrier answered ${response.status}` };
    },
  };
}
