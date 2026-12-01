---
title: Refund module
---

The refund module provides the `issue_refund()` function. A refund is refused 90 days after the
invoice was paid.[^window] The client is emailed a receipt.[^receipt]

[^window]: [`WINDOW_DAYS`](../../ledgerly/refund.py) is 90.
[^receipt]: [`send_receipt()`](../../ledgerly/refund.py) emails the client.
