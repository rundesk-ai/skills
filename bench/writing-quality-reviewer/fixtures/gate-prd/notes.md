# Compliance notes (source)

- Every lead goes through three checks at ingest, before any buyer can see it, in this order: our suppression list, the national do-not-call registry, the consumer's consent record.
- If any check rejects, the lead is rejected.
- Each check's result and timestamp are stored with the lead.
- We buy the registry data.
- Not decided: what to do when the registry times out.
