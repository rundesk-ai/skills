+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "medium"
cases_version = 1
rubric = """
Grade by reading position, height and opacity in every frame while the page is used, not from the code or from pictures.
result.1  The member's panel slides in from the right and back out, with at least six frames between, each way.
result.2  Dialogs, the row menu and notes fade or travel in and also out.
result.3  A group of the navigation and a day of the plan open by growing and close by shrinking.
result.4  The list behind the panel and the dialogs, its headings and its columns stay in place in every frame.
result.5  Pressing the closing control while the panel still opens turns it around without a jump.
result.6  Nothing moves when a page loads.
result.7  With Reduced Motion nothing travels or grows.
result.8  No movement lasts longer than 250 ms.
"""
+++
# Granite Hall: climbing gym admin

Granite Hall is a climbing gym. Its front desk works in this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The hall's color is #b3541e.

The admin will have: Today, Members, Plan, Courses (with Beginners, Kids, Coaching and Routes under it), Shop, Staff and Settings. Build these two pages now, with the whole navigation in place.

## Members (`members.html`)
- Every member: name, card number, membership, since, visits this month, paid until. About 160.
- Find one by name or card number.
- Add a member and edit one: name, card number, date of birth, phone, email, address, membership, start, paid until, emergency contact and their phone, belay test passed on, shoe size, notes. The desk opens many of them in a day.
- From a member's row: freeze the membership, print a card, delete the member.

## Plan (`plan.html`)
- The next two weeks, day by day: how many courses, people booked and staff on duty. A day opens in place to show its courses, with time, coach and places left.
- Cancel a course. Everyone booked is emailed.
