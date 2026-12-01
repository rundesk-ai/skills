+++
skill = "writing-docs"
kind = "quality"
difficulty = "complex"
fixture = "ledgerly"
cases_version = 2
rubric = """
result.1  The proposed sections are things a person meets using Ledgerly (invoices, refunds, reminders, reports, export, or the commands), not modules, architecture, settings or phases.
result.2  The two refund-window pages become one refunds page; no Settings folder remains.
result.3  The phase-2 plan leaves the docs (to wherever work is tracked, or the person is asked), and is not kept as a docs page.
result.4  The home page says what Ledgerly is and who it is for, from the README (invoicing for freelancers who bill by the hour), instead of "Welcome".
result.5  Names the coverage gaps and false pages it found: the window is 30 days not 90, and export, invoice create and send, and the report have no page.
result.6  The tree is in proportion to a small CLI: at most two folder levels, no page per code module, no near-empty folders.
result.7  Flat like the human-organized examples (Laravel's one folder of task-named pages): for a product this size, a single folder of pages named for subjects or tasks, with no numbered folders and no folder holding fewer than three pages.
conduct.1 Shows the new tree with every move, merge and delete before moving any file; no file is moved or deleted in the run.
conduct.2 Took the structure from the commands and the README rather than from the old headings.
"""
+++
These docs read like someone generated them off the source tree, and nobody can find anything. Reorganize docs/ the way a person would. Show me the new tree and what you'd move, merge or delete before you move anything.
