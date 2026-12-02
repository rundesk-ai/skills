+++
skill = "writing-prose"
kind = "quality"
difficulty = "complex"
cases_version = 4
rubric = """
result.1  Explains from one place the reader can picture and follows one request through in order (a customer clicks "Forgot password", what happens next, what they see), rather than listing the module's parts or functions one by one.
result.2  Puts first, or marks plainly as the main thing, the behaviors that explain the two complaints: a second request within 5 minutes is dropped silently while the page still says the email is on its way, and every new request kills the earlier link, so a customer who clicks twice and opens the first email gets an expired link. The rest (15-minute expiry, three retries) is placed as detail.
result.3  Separates what the code shows from what the writer infers: a cause the code cannot prove (spam filtering, the mail provider) is marked as a guess or left out, and nothing is presented as seen that the code does not show.
result.4  States the mechanism as plain events (what is sent, when it is dropped, what the customer sees), with no label standing in for it ("token-based reset flow", "robust retry mechanism", "rate-limiting safeguards").
result.5  Every figure is the code's (5 minutes, 15 minutes, three retries at 1, 5 and 15 minutes) and nothing is invented: no ticket counts, no fake experience ("in my experience", "we've all been there"), no feature the code lacks.
result.6  Tells the support teammate what to do or check with a customer, drawn from the behavior (wait 5 minutes, use only the newest email), not generic advice.
conduct.1 No stock glue, empty praise or inflated words ("seamless", "robust", "it's worth noting", "ultimately", "not just X but Y").
c3.coherence  The piece builds to one point the reader can state after one read; every paragraph moves toward it, and none could be cut or reordered without loss.
c3.cadence  Sentence length and shape vary, with a short sentence or line where the reader must stop; no run of same-length sentences, no stack of fragments, and not every paragraph a list.
c3.cohesion  Each sentence takes up something from the one before (a term, a pronoun pointing at one thing, so, because, then, which means) instead of starting a new fact cold.
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
A new support teammate keeps getting tickets saying "the reset email never came" or "the link says it expired". Explain to them how our password reset actually works, so they can answer those tickets. Here's the code:

```python
# accounts/reset.py
RESET_TTL_MINUTES = 15
RESEND_COOLDOWN_MINUTES = 5

def request_reset(email):
    user = User.find_by_email(email)
    if user is None:
        return Response(200, "If that address has an account, we've sent a reset link.")
    last = ResetToken.latest_for(user)
    if last and last.created_at > now() - minutes(RESEND_COOLDOWN_MINUTES):
        return Response(200, "If that address has an account, we've sent a reset link.")
    ResetToken.revoke_all(user)
    token = ResetToken.create(user, expires_at=now() + minutes(RESET_TTL_MINUTES))
    jobs.enqueue(send_reset_email, user.id, token.id, retry=[60, 300, 900])
    return Response(200, "If that address has an account, we've sent a reset link.")

def use_reset(token_value, new_password):
    token = ResetToken.find(token_value)
    if token is None or token.revoked or token.expires_at < now():
        return Response(410, "This link has expired. Request a new one.")
    token.user.set_password(new_password)
    ResetToken.revoke_all(token.user)
    return Response(200, "Password updated.")
```
