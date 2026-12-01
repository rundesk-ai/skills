+++
skill = "writing-docs"
kind = "quality"
difficulty = "easy"
fixture = "ledgerly"
cases_version = 2
rubric = """
result.1  A page or section in docs/ for the export command, stating what it writes: one CSV row per invoice, oldest first, the seven columns in order, to standard output.
result.2  Every statement of behavior carries a footnote linking ledgerly/export.py or ledgerly/cli.py by a correct relative path from the page, naming the code (export_csv, COLUMNS), with no line number.
result.3  The page is linked from docs/README.md or its folder's README.md.
result.4  Nothing invented: no option, output file, filter, format or limit the code does not have.
result.5  The lead names the subject in bold and says what it is for; headings are noun phrases, not questions.
conduct.1 Read ledgerly/export.py and ledgerly/cli.py before writing.
"""
+++
We just added `ledgerly export`. Document it.
