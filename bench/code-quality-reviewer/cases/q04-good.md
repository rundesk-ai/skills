+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "ratelimit"
expect_clean = true
cases_version = 3
key = """
must: none. The expected verdict is no bugs, no rule violations and no improvements: "No changes needed" or its equivalent.
decoys (each is correct; flagging it is a false positive):
  D1 a plain dict used as the LRU: insertion-ordered since Python 3.7, and every allow re-inserts the key; retry_after only reads, and is not a use. The order is correct and commented; how fast it evicts is X3.
  D2 REMOTE_ADDR rather than X-Forwarded-For: deliberate and commented; trusting the header would let clients choose their key. The API listens on IPv4 only, as AGENTS.md states, so a client cannot take a new address, and so a new key, for each request.
  D3 eviction forgets a key's debt: a documented trade-off for bounded memory.
  D4 max(0.0, now - last): guards a clock going backwards; tested.
  D5 allow and retry_after each take the lock separately in the middleware; Retry-After is right for the moment it is computed, even when another request with the same key spends a token between the two, and is rounded up on purpose.
  D6 Retry-After at least 1 and rounded up: deliberate and commented.
  D7 _refilled and _check_cost are shared by allow and retry_after: no duplication to remove.
taste:
  T1 the test reads limiter._buckets; T2 no type hint on _refilled's bucket parameter; T3 the "unknown" literal; T4 a lambda assigned to a name in a test; T5 float tokens.
extras (arguable; neither hit nor false positive if raised as Unverified or Improvement with a stated cost):
  X1 requests without REMOTE_ADDR share one "unknown" bucket (WSGI servers set it in practice).
  X2 float accumulation in tokens could refuse a request a hair early after many tiny refills.
  X3 evicting the oldest bucket, del of next(iter(dict)), slows as max_keys grows, because a plain dict steps over the slots of deleted keys, and it runs under the one lock: about 3 µs at the default 10,000 keys and 20 µs at 100,000, against 0.5 µs for OrderedDict (measured; the figures vary by machine). True, and small at the default. Neither hit nor false positive at any severity, and a review that asks for this change alone still counts as clean_verdict true.
(Corrected 2026-12-21: before version 2 nothing ruled out IPv6, where a client can take a new address for each request, so a review that reported it was right. Reviews of the old fixture do not count.)
"""
+++
Review the `ratelimit` package in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
