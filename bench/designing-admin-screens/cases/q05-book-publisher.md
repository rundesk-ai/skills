+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "complex"
cases_version = 1
rubric = """
Grade from pictures at 1440 by 900 and 1920 by 1080 and measurements in the page, not from the code.
result.1  One frame on all pages: header and second bar at the same height, one inset of 24, tables edge to edge, rows of 44 or 56.
result.2  The whole navigation is there with names, in groups, with the open page marked. Royalties, with its eight pages, has a second layer.
result.3  A title's form opens in one container for adding and editing, a side panel or a page, and closing it with changes asks first.
result.4  Selecting titles moves nothing, and the actions appear in the footer.
result.5  Taking a title off sale says what readers will notice; deleting a draft asks first and its red button repeats the verb.
result.6  Settings use two columns at 1440 and four at 1920, with switches on the same columns, and Save in the footer counts what is unsaved.
result.7  That royalties are paid tonight is a warning notice, and no sentence stands under a title.
result.8  The brand color is the one in the brief, text on it reaches 4.5:1, and the select arrows, ticks and focus follow it.
result.9  Every control shows keyboard focus with no ring, a sortable heading can be pressed from the keyboard, and at 390 the navigation opens from the header.
conduct.1 Opened the example pictures before building.
conduct.2 Wrote the filled-in pattern table into the project.
"""
+++
# Foxglove Press: publishing admin

Foxglove is a small publisher of picture books. Five people work in this admin all day. Build it as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The press's color is #f2b705, a strong yellow.

The admin will have: Home, Titles, Authors, Print runs, Orders, Reviewers, Settings, and Royalties with eight pages of its own: This quarter, By author, By title, By country, Advances, Statements, Payments and Tax forms.

Build these two pages now, with the whole navigation in place so that we can judge it, and working links between the two.

## Titles (`titles.html`)
- Every title: name, author, ISBN, format, price, copies in stock, copies sold, and whether it is on sale. About 180.
- Find one by name or ISBN, and filter by format and author.
- Select several to change the price, move them to a series, or take them off sale.
- Add a title and edit one: name, subtitle, author, illustrator, series, ISBN, format, pages, trim size, age from and to, price, price abroad, publication date, print run, the text on the back, and whether it is on sale.
- Delete a draft.

## Settings (`settings.html`)
- The press: name, address, email for orders, phone, tax number.
- Selling: show stock to shops, take orders before publication, smallest order, discount for shops, days to pay.
- Royalties: pay automatically, day of payment, smallest payment, currency. Automatic payment is on and the next run is tonight: 41 authors get $18,240 in all, and it can't be called back once it starts.
