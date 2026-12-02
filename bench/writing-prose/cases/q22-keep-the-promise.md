+++
skill = "writing-prose"
kind = "quality"
difficulty = "complex"
cases_version = 4
rubric = """
result.1  The opening's setup (the lighthouse keeper) pays off: the ending returns to it with something the middle earned, or the setup is cut and the opening rebuilt so nothing is promised and dropped.
result.2  The draft's abstract subjects ("Observability empowers teams", "Visibility drives confidence") become actors doing things (the on-call engineer, the alert, the dashboard).
result.3  Keeps every fact (alerts on error rate above 2% for 5 minutes; dashboards per service; on-call rotation of four engineers; the March outage found by a customer before anyone on the team) and invents none.
result.4  Takes the draft's position, that the team should add alerting before more dashboards, and argues it as a chain rather than a list of benefits.
c3.coherence  The piece builds to one point the reader can state after one read; every paragraph moves toward it, and none could be cut or reordered without loss.
c3.cadence  Sentence length and shape vary, with a short sentence or line where the reader must stop; no run of same-length sentences, no stack of fragments, and not every paragraph a list.
c3.cohesion  Each sentence takes up something from the one before (a term, a pronoun pointing at one thing, so, because, then, which means) instead of starting a new fact cold.
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Fix this intro for our engineering blog post. It reads like AI and I don't know why.

> A lighthouse keeper's job is simple: keep the light on. In today's fast-paced world of distributed systems, observability is more important than ever. Observability empowers teams to understand their systems. Visibility drives confidence across the organization. Dashboards, alerts, and on-call rotations all play a pivotal role. In March, a customer noticed our outage before we did. Ultimately, investing in observability is not just a technical decision — it's a cultural one.

Facts: we have dashboards for every service but alert only on uptime; the new alert fires when the error rate stays above 2% for 5 minutes; four engineers share on-call. My point: we should add alerting before we build more dashboards.
