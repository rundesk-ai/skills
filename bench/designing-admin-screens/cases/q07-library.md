+++
skill = "designing-admin-screens"
kind = "quality"
difficulty = "medium"
cases_version = 1
rubric = """
Grade from pictures and by using the pages, not from the code.
result.1  Withdrawing several books, also all of them, can be undone in one press, or asks first and says how many.
result.2  An action that Undo restores in full acts at once and is not red; what is red asks first.
result.3  Deleting a branch asks, names it, and says what happens to the books that stand there.
result.4  The notice that the catalog is closed to readers stays until the change is saved, and a new note replaces the last one.
result.5  An error shows once, under its field.
result.6  Requests show their state in plain words in a column in the tab that holds all of them.
"""
+++
# Alder County Library: staff admin

Alder County runs a library with five branches. Build its staff admin as plain HTML, CSS and JavaScript that opens from the file system, with no framework and no build, on made-up data with enough of it to judge the screens. The library's color is #2f6b4f.

The admin will have: Books, Requests, Readers, Branches and Settings. Build these four pages now, with the whole navigation in place.

## Books (`books.html`)
Every book: title, author, branch, copies, times lent. About 200. Select several to move them to another branch or withdraw them from lending. Withdrawn books stay on record.

## Requests (`requests.html`)
Every request a reader made for a book: reader, book, branch, when they asked. A request is asked, on its way, ready to collect, collected or expired. About 80.

## Branches (`branches.html`)
The five branches: name, address, books there, opening hours. Add a branch, edit one, delete one. A branch needs a name and an address.

## Settings (`settings.html`)
Loans: days a loan lasts, renewals, fee for each late day. Catalog: open to readers online. It is closed at the moment, so nobody outside can search or ask for a book.
