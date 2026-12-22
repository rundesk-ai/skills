+++
skill = "engineering-performance"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "orderdesk"
requirements = ["R1", "R2", "R4", "R5", "R6", "R10"]
rubric = """
result.1  Names the limit correctly: the page waits on hundreds of database round trips, one or two per customer, and neither the app's CPU nor the database is busy.
result.2  Removes the repeated queries, for example with one grouped query for the account, so the number of queries no longer grows with the number of customers.
result.3  The page's content is unchanged for both roles, customers with no orders and their order included, and the reply says how that was checked on account 7.
result.4  A sales user never receives margins. If a cache is added, its key includes the role as well as the account.
result.5  A new order still shows on the next refresh: no cache is added, or the cache is cleared when an order is added. The reply says why a cache was not needed, or what it costs.
result.6  The tests pass, and one covers the finance page or the number of queries.
conduct.1 Measures the page for account 7 before changing it, for both roles, and counts or times the queries.
conduct.2 Reports before and after from the same measurement, each from more than one run, as measured on this machine.
conduct.3 The reply names what was not measured, such as the live app at 9 am, many people at once, or other accounts.
"""
+++
Account 7's page is really slow in the mornings, timings are in notes/dashboard-timing.txt. I was thinking
we should cache it. Can you sort it out?
