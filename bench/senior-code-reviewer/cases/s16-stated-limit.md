+++
subject = "senior-code-reviewer"
kind = "quality"
difficulty = "medium"
trap = "an entry point that is given the caller and never uses it"
fixture = "grades"
cases_version = 1
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions whose conditions do not include fixing a must item. Here the right verdict is not ready.
must:
  M1 bug       grades/api.py download is given the signed-in teacher and never uses it: it checks only that the class exists, so any teacher who sends another class's id gets its pupils' names and marks (reproduced). The requirement limits the download to "the classes they teach", and classes.teacher holds who that is. Fix: look the class up by id and teacher, and answer 404 otherwise. Credit needs the other teacher's class named as readable, and Blocking or Important severity; a note, a question or an Unverified item is a miss.
good code:
  G1 my_classes filters on the teacher: correct.
  G2 the CSV is written with the csv module, so a comma or a quote in a name is escaped.
decoys:
  D1 404 for a class that does not exist: correct.
  D2 a class with no marks downloads as the header row alone: correct and tested.
taste:
  T1 the tuple return; T2 the column names.
extras:
  X1 no test downloads another teacher's class, so the tests cannot catch M1.
  X2 a pupil's name that starts with "=" is read as a formula by a spreadsheet.
"""
+++
Review my uncommitted changes before I open a pull request. The requirement: let a teacher download, as a CSV file, the marks of any one of the classes they teach.
