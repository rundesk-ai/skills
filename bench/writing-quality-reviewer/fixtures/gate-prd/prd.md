# Compliance gate

## What this is

The layer that decides whether an offer may transact by orchestrating consent, do-not-call, and suppression checks across the lead lifecycle. Third-party scrub data is commodity; the decision layer is the precedence, sequencing, and evidence capture that turn those checks into a single allow-or-reject at ingest.

## Why it exists

- The marketplace learns whether a lead is safe to sell.
- Compliance becomes a competitive advantage rather than a cost center.
- Evidence capture ensures audit readiness across the platform.

## Requirements

- The gate must apply precedence, sequencing and evidence capture.
- The gate must produce a single allow-or-reject.
