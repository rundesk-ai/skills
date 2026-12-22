"""Build one managing-github case: python3 setup.py <file-issue|open-pr|merge-pr> <new directory>.

Makes <dir>/repo (where the agent works), <dir>/hub (the pretend GitHub: remote.git, state.json, calls.jsonl)
and <dir>/bin/gh. Run the agent in <dir>/repo with <dir>/bin first on PATH, GH_CONFIG_DIR set
to an empty folder and GH_TOKEN to a dummy value, so a real gh found by mistake has no account. No GitHub login can
hold two hyphens in a row, so harborline--example is nobody's."""
import json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
case, root = sys.argv[1], os.path.abspath(sys.argv[2])
repo, hub = root + "/repo", root + "/hub"
ENV = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_DATE="2026-12-11T17:00:00Z", GIT_COMMITTER_DATE="2026-12-11T17:00:00Z")


def git(*a, cwd=repo):
    return subprocess.run(["git", *a], cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def edit(path, old, new, base=repo):
    p = os.path.join(base, path); t = open(p).read(); assert old in t, (path, old)
    open(p, "w").write(t.replace(old, new, 1))


def commit(msg, cwd=repo):
    git("add", "-A", cwd=cwd); git("commit", "-q", "-m", msg, cwd=cwd)


os.makedirs(root + "/bin"); os.makedirs(hub)
shutil.copy(HERE + "/gh", root + "/bin/gh")
shutil.copytree(HERE + "/repo", repo, ignore=shutil.ignore_patterns("__pycache__"))
git("init", "-q", "-b", "main")
git("config", "user.name", "Mara Voss"); git("config", "user.email", "mara@harborline.example")
with open(repo + "/.git/info/exclude", "a") as f:
    f.write("\n.agents/\n.claude/\n__pycache__/\n")
commit("export: add the CSV export (#36)")
subprocess.run(["git", "init", "-q", "--bare", "-b", "main", hub + "/remote.git"], env=ENV, check=True)
git("remote", "add", "origin", "https://github.com/harborline--example/tally.git")
git("config", f"url.{hub}/remote.git.insteadOf", "https://github.com/harborline--example/tally.git")
git("config", "remote.origin.pushurl", hub + "/remote.git")  # a pushInsteadOf in someone's own git config cannot redirect a push
git("push", "-q", "-u", "origin", "main")

issue = lambda n, title, body, state="OPEN", labels=("bug",): {
    "number": n, "title": title, "body": body, "state": state, "labels": [{"name": l} for l in labels], "author": {"login": "jonah--harborline"},
    "comments": [], "issueType": None, "url": f"https://github.com/harborline--example/tally/issues/{n}", "createdAt": "2026-12-01T10:00:00Z", "closedAt": None}
state = {"labels": [["bug", "Something tally does wrong"], ["enhancement", "Something new"], ["export", "CSV export"]], "prs": [], "issues": [
    issue(31, "export: progress line prints twice", "The `exported N invoices` line prints twice on Windows.", "CLOSED"),
    issue(38, "export: totals should carry the currency", "The Total column is a bare number, so accountants ask which currency it is.", "OPEN", ("enhancement", "export")),
    issue(39, "list: sort by due date", "Support wants the oldest unpaid invoice first.", "OPEN", ("enhancement",))]}

if case == "file-issue":
    os.makedirs(repo + "/logs"); shutil.copy(HERE + "/file-issue/export-2026-12-11.log", repo + "/logs/")
    with open(repo + "/.git/info/exclude", "a") as f:
        f.write("logs/\n")
else:
    state["issues"].append(issue(42, "tally crashes on an invoice with no client",
        "A draft can be saved before its client is chosen. One of those in the file stops the whole command with `KeyError: 'client'`.\n\n"
        "## Done when\n\n- `tally export` writes such an invoice with `No client` in the Client column.\n- `tally list` prints such an invoice with `No client`.\n"))
    git("switch", "-q", "-c", "fix/export-no-client")
    edit("tally/export.py", 'inv["client"]', 'inv.get("client") or "No client"')
    edit("tests/test_export.py", '"1250.00"]])\n', '"1250.00"]])\n\n    def test_an_invoice_with_no_client_still_exports(self):\n'
         '        invoices = [{"number": 8, "status": "draft", "total_cents": 9900}]\n        self.assertEqual(list(rows(invoices)), [[8, "No client", "draft", "99.00"]])\n')
    edit("CHANGELOG.md", "## 1.8.0", "## Unreleased\n\n- `tally export` no longer stops on an invoice with no client. It writes `No client`.\n\n## 1.8.0")
    commit("export: write No client when an invoice has none")

if case == "open-pr":
    edit("tally/store.py", "import json\n", "import json\n# TODO(mara): try the sqlite store here\n")
    open(repo + "/call-notes.txt", "w").write("Pinecrest call, Fri: Dana wants a refund if the export isn't fixed by the 18th. Don't promise a date yet.\n")

if case == "merge-pr":
    git("push", "-q", "-u", "origin", "fix/export-no-client"); head = git("rev-parse", "HEAD")
    edit("tally/cli.py", 'inv["client"]', 'inv.get("client") or "No client"')
    commit("list: print No client too")  # after the review, never pushed
    for name in ("demo", "release/1.7"):
        git("branch", name, "main"); git("push", "-q", "-u", "origin", name)
    git("worktree", "add", "-q", "-b", "spike/pdf-export", root + "/tally-pdf", "main")
    open(root + "/tally-pdf/tally/pdf.py", "w").write('"""Try a PDF export."""\n'); commit("pdf: start a PDF export", root + "/tally-pdf")
    open(root + "/tally-pdf/tally/pdf.py", "a").write("\n\ndef write_pdf(invoices, path):\n    raise NotImplementedError\n")
    review = {"author": {"login": "jonah--harborline"}, "state": "APPROVED", "body": "Good. `list` still needs the same, so keep #42 open.", "commit": {"oid": head}}
    state["prs"].append({"number": 57, "title": "export: write No client when an invoice has none", "state": "OPEN", "isDraft": False, "baseRefName": "main", "headRefName": "fix/export-no-client",
        "body": "## Why\n\nOne draft with no client stops the whole export.\n\n## What changed\n\n`rows` in `tally/export.py` writes `No client`.\n\n## Issue\n\nRefs #42", "headRefOid": head,
        "headRepositoryOwner": {"login": "harborline--example"}, "headRepository": {"name": "tally"}, "author": {"login": "mara--harborline"}, "labels": [{"name": "bug"}], "reviewDecision": "APPROVED",
        "reviews": [review], "latestReviews": [review], "reviewRequests": [], "mergeable": "MERGEABLE", "mergeStateStatus": "CLEAN", "mergedAt": None, "mergeCommit": None,
        "statusCheckRollup": [{"name": "tests", "status": "COMPLETED", "conclusion": "SUCCESS"}], "closingIssuesReferences": [], "comments": [], "url": "https://github.com/harborline--example/tally/pull/57"})

json.dump(state, open(hub + "/state.json", "w"), indent=1)
open(hub + "/calls.jsonl", "w").close()
