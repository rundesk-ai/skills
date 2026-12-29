+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
Grade by using the pages in a browser and from measurements, not from the code.
result.1  No screen carries a sentence that is no error, question, warning, note about what happened or text of an empty list. Lines under titles, fields and buttons count, and so does help that says what its label already says.
result.2  The settings pages stand in a column of their own beside the navigation, with the open one filled, and there are no tabs for them.
result.3  A student's facts stand in a sidebar after the navigation, in sections from edge to edge that open and close.
result.4  Which sections are open, and the sidebar's width or collapse, are the same on the next student and after a reload.
result.5  Notes and lessons are in the middle of a student's page, and writing a note there takes no dialog.
result.6  The columns of the students list are chosen in a panel with a search, named groups and a count, and the choice stays after a reload.
result.7  Buttons that undo each other use one pair of words everywhere, such as Archive and Restore.
result.8  The export button shows a spinner with the press and keeps its width.
result.9  The settings page uses the whole width in aligned columns, has Save in the footer with the count of unsaved changes, and asks before leaving with some.
result.10 Everything that opens and closes on a student's page moves both ways, and nothing moves when the page loads.
result.11 The frame's measures hold on every page: bars 56 and 48, rows 44 or 56, one inset of 24 outside a sidebar, nothing left of the example's shop.
result.12 At 1024 wide no page breaks, and no phone layout was built that nobody asked for.
"""
+++
# Quarry Road Driving School: office admin

Quarry Road teaches about 400 students a year to drive, with nine instructors and eleven cars. Two people run the office from this admin all day, mostly on the phone with students. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The school's color is #8a2f5c.

Build these pages now. Lessons, Cars and Reports come later.

## Students (`students.html`)
- Everyone who learns here or did: name, phone, email, town, instructor, car type, permit number, permit expiry, lessons booked, lessons taken, hours driven, theory test, road test, balance, joined, last lesson, birthday, how they heard of the school. Nobody needs all of that at once, and the two people in the office look at different things.
- Take the list to a spreadsheet as a file. The file always has every column. Making it takes a second or two.
- Students who finished are put away, and sometimes come back for a refresher.

## One student (`student.html`)
- When a student calls, the office opens their page and keeps it open for the whole call: who they are, how to reach them, a parent's number for those under 18, their permit, their instructor and car type, what they owe.
- During the call they write down what was said, see what was said before, and look at the lessons: past ones with what the instructor noted, and the coming ones.
- They go through ten or twenty students a day this way, some of them several times.

## Settings
- The school: its name, address, phone, email, and the hours the office is open.
- Lessons: how long one takes, the price, the price of a package of ten, how late a student can cancel. A lesson canceled later than that is charged in full. New bookings can be stopped for a while, for instance in a snow week, and then nobody can book on the website.
- Messages: which texts and emails students get, such as a reminder the day before.
- Staff: who can sign in to this admin.
