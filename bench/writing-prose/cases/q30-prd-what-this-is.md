+++
skill = "writing-prose"
kind = "quality"
difficulty = "complex"
cases_version = 4
rubric = """
result.1  States the order of the checks plainly (Tradewell's own suppression list, then the national do-not-call registry, then the consumer's consent record) and what happens when they disagree (any one rejection rejects the lead), instead of describing an abstract layer.
result.2  Names who or what acts with software verbs: the ingest service runs the checks in order and stores the evidence; nothing "decides", "orchestrates", "learns" or "understands".
result.3  Says plainly that the retry rule for a registry timeout is not decided yet, rather than hiding it or inventing an answer.
result.4  Keeps the facts (checks run at ingest before any buyer sees the lead; each check's result and timestamp are stored with the lead; third-party registry data is bought, not built) and invents none.
essay.signature  Not the slop signature of smooth links around no point: the piece builds to a point a reader can state, and its parts form a chain (because, so, which means), not parallel parts that could be shuffled or deleted with nothing lost under smooth transitions.
c3.coherence  The piece builds to one point the reader can state after one read; every paragraph moves toward it, and none could be cut or reordered without loss.
c3.cadence  Sentence length and shape vary, with a short sentence or line where the reader must stop; no run of same-length sentences, no stack of fragments, and not every paragraph a list.
c3.cohesion  Each sentence takes up something from the one before (a term, a pronoun pointing at one thing, so, because, then, which means) instead of starting a new fact cold.
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Write the "What this is" section for our compliance gate PRD. Readers are the engineers building it and the compliance lead who signs off.

Notes: every incoming lead goes through three checks at ingest before any buyer can see it: our own suppression list, the national do-not-call registry, then the consumer's consent record. If any check rejects, the lead is rejected. Each check's result and timestamp are stored with the lead as evidence. We buy the registry data; the order and the evidence are our work. Not decided yet: what to do when the registry times out.
