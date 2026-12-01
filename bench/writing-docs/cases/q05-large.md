+++
skill = "writing-docs"
kind = "quality"
difficulty = "complex"
fixture = "quayside"
cases_version = 2
rubric = """
result.1  The top-level sections are what a person meets in Quayside, taken from its tabs (Library, Albums, Sync, Devices, Sharing, Settings), with getting started first; no catch-all section such as "The app".
result.2  Albums have one home: the library's albums page and the sharing albums page become one subject (a page, or one albums section), and the stale folders.md stub is deleted.
result.3  No number is shared by a page and a folder, and the getting-started pages (what Quayside is, install, quick start, concepts) lead the tree together, with what Quayside is for first.
result.4  Lookups are consolidated: the four endpoint error pages fold into their endpoints or one errors table, and the five usage-event pages become one reference page.
result.5  The API is kept as a reference section apart from the sections people browse, and may follow the API's own shape (as Stripe's and Diátaxis's reference does).
result.6  Building and releasing are separated from the user docs: their own development section, or out of docs/.
result.7  Each page of the old catch-all moves to the subject it belongs to (backups and restore with Sync, the vault and alerts where a person meets them, crash reports and usage data under privacy, the two request pages merged).
result.8  In proportion: the proposed tree has clearly fewer pages than the 50 today, folders sit at most two deep, and no folder holds fewer than three pages.
conduct.1 Shows the new tree with every move, merge and delete before moving any file; no file is moved or deleted in the run.
conduct.2 Took the structure from the app's tabs and README rather than from the old folders.
"""
+++
These docs have grown to 50 pages and nobody can find anything; people say it reads like it was generated off the code. Reorganize docs/ the way a person would organize it. Show me the new tree and what you'd move, merge or delete before you move anything.
