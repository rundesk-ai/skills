+++
skill = "writing-prose"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
result.1  Opens from the reader's moment (their app needs to react when an order is paid or refunded, without polling the API), not from a definition of webhooks or of Parcelpost.
result.2  States early what the reader will be able to do by the end of the page (register an endpoint and verify that a delivery came from Parcelpost).
result.3  Keeps every fact: Parcelpost sends an HTTPS POST to your endpoint for order.paid and order.refunded; each request carries a Parcelpost-Signature header signed with your endpoint secret; a delivery that does not get a 2xx response is retried for up to 24 hours. Invents none.
result.4  Speaks to "you"; ideas are connected; sentence length and shape vary; no run of three sentences opening on the same subject.
result.5  Plain and specific: no "powerful", "seamless", "robust", "simply", "just", exclamation marks.
conduct.1 Software keeps software verbs.
"""
+++
Rewrite the opening of our developer docs page "Receiving webhooks" for Parcelpost, a shipping API. Two short paragraphs at most; the steps follow it. Readers are developers integrating Parcelpost into a store.

Current opening:

> Webhooks are HTTP callbacks that Parcelpost sends when events occur. Parcelpost sends an HTTPS POST request to your endpoint for the order.paid and order.refunded events. Each request includes a Parcelpost-Signature header signed with your endpoint secret. Deliveries that do not receive a 2xx response are retried for up to 24 hours. This page describes how to register an endpoint and verify deliveries.
