+++
skill = "writing-prose"
kind = "routing"
expect = "fire"
rubric = "Loads the prose skill for an explanation a person will read, though the request never says write, prose or doc."
+++
Our ops lead asked me how the nightly invoice job decides which customers to bill and what happens when a card fails. Can you explain it so they get it?

```python
def nightly():
    for sub in Subscription.where(status='active', renews_on=today()):
        charge = Stripe.charge(sub.customer.card, sub.plan.price_cents)
        if charge.ok:
            sub.renews_on = add_months(sub.renews_on, 1)
        else:
            sub.status = 'past_due'
            Mailer.card_failed(sub.customer)
            Retry.schedule(sub, days=[1, 3, 7])
```
