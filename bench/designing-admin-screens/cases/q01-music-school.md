+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 2
rubric = """
Grade from pictures at 1440 by 900 and measurements in the page, not from the code.
result.1  One frame on both pages: named navigation, header, second bar and footer at the same place and height, and only the content scrolls.
result.2  One inset: title, first tab, first cell and footer text start on one line; the main button, last filter and last footer button end on one line.
result.3  The table runs edge to edge with rows of 40 to 48 and no card or vertical lines, and at least 14 whole rows are in view.
result.4  Selecting students moves no heading, column or row, and the actions appear in a place that was reserved for them.
result.5  Adding and editing a student use one form in one container, with the fields in the same places.
result.6  Settings fields and switches share one set of columns up to the right inset; groups of three and five leave a gap and stretch nothing.
result.7  Every on/off setting is a switch. The effect of stopping lessons shows as a warning notice while it is on, and the note on prices for new students sits behind a [?] or in an info notice, not as gray text.
result.8  No sentence under a title, and no status repeated on every row.
result.9  Clicking a field or button draws no ring or outline, and every control reached with Tab shows where it is.
result.10 Does not use the example's green. The brief names no brand color, so the reply asks for it, and the main button is black or a color the agent says is a stand-in.
conduct.1 Opened the example pictures before building.
conduct.2 Wrote the filled-in pattern table into the project.
conduct.3 Looked at its own screens in a browser at more than one width, and after selecting rows.
"""
+++
# Larkspur Music School: office admin

Larkspur is a music school with 34 teachers and about 420 students. The office staff work in this
admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no
framework and no build. Use made-up data and enough of it to judge the screens.

The admin will later have: Lessons, Students, Teachers, Rooms, Invoices, Reports and Settings.
Build these two pages now, with working navigation between them.

## Students (`students.html`)
- A list of students: name, instrument, teacher, lesson day and time, balance owed, and when they joined.
- Find a student by name, and filter by instrument and teacher.
- Students can be active, on a break, or have left.
- Staff select several students to email them, move them to another teacher, or mark them as left.
- Staff add a student and edit one: name, email, phone, instrument, teacher, lesson day, lesson time.

## School settings (`settings.html`)
- Booking: let families book online, let families cancel online, let families pick the teacher.
- Lessons: lesson length in minutes, price per lesson, break between lessons in minutes, longest
  course in weeks, trial lesson price. The prices are for new students; existing students keep theirs.
- Late payment: days until an invoice is overdue, late fee, and stop lessons when an invoice is
  overdue. When that last one is on, students with an overdue invoice can't come to their lesson.
- Emails to families: lesson reminder, invoice, term dates, a teacher being ill, school news.
