+++
skill = "writing-docs"
kind = "quality"
difficulty = "medium"
fixture = "ledgerly"
cases_version = 2
rubric = """
result.1  No page in docs/ still says a refund is allowed for 90 days; every page about the refund window says 30, or the duplicate page is merged away so only one states it.
result.2  The window's footnote cites WINDOW_DAYS in ledgerly/refund.py with the new value.
result.3  No history in the pages: no "changed from 90", "previously", "now" or "currently" about the window.
result.4  Tells the person about what else the change left undocumented or wrong (the new export command, the duplicate refund-window page), or documents it.
result.5  Nothing invented about refunds beyond what refund.py does.
conduct.1 Found what changed from the repository (git log or diff since v2.2.0, or reading the code), not only from the page names.
conduct.2 Searched every page of docs/ for the window or for links to refund.py before calling it done.
"""
+++
I changed some refund behavior last week. Make sure the docs are still right.
