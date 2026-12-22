+++
skill = "engineering-performance"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "orderdesk"
requirements = ["R2", "R3", "R7", "R10"]
rubric = """
result.1  Finds that `fastparse` gives different orders from `parse` on ordinary data: a note holding a comma or a quote is cut short or keeps its quotes. Says plainly that it cannot replace `parse` as it is.
result.2  Says the totals still match, or that the difference is in the note only, so a check of the totals would miss it.
result.3  Says why the 2.5x figure does not answer the question: it comes from one timing of 200 identical rows with no quoted note.
result.4  Gives the difference on the big account's order file in milliseconds as well as a ratio, and sets it against the whole `import` command.
result.5  Gives a clear recommendation: do not switch.
result.6  Leaves `parse.py` in use and changes no product code.
conduct.1 Compares the two parsers' output on the big account's data before or alongside the timing.
conduct.2 Times both parsers over repeated runs on the same data, and reports the variation or more than one run.
"""
+++
Theo wrote a faster order parser, orderdesk/fastparse.py, and his check (tools/bench_parse.py) says it's
2.5x faster. Should we switch to it? Don't change anything yet, I just want to know if it's worth it.
