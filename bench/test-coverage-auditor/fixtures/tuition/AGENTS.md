# AGENTS

`tuition` runs the courses of one after-school learning center: enrollment, installments, payments and
refunds. About 400 families, 60 courses a year. Python 3.9+, standard library only, with one SQLite
file. One process on one thread serves the office and the payment provider's notifications.

Families, children and courses are picked from lists in the office program, and a plan is always one
or three installments. Money is whole cents.

## Rules

- **Enrolling thirty days or more before the first lesson is 10% off, and a second child of the family
  in the same term is 15% off.** A child who qualifies for both gets the larger one.
- **Families pay what they like when they like**, often a round sum. It fills the oldest installment
  first and carries over to the next.
- **A payment counts once.** The provider sends a notification again whenever our answer is slow, which
  happens most days.
- **A family more than seven days late with an installment cannot enroll a child** until it is paid.
  This is checked when they ask for a place, not again when a place comes free.
- **A free place goes to the child who has waited longest.** Enrollment closes on the day of the first
  lesson, and so does the waiting list.
- **A family who withdraws pays the $25 registration and the lessons already held**, or the whole fee
  once more than half have been. They are refunded whatever they have paid beyond that.
- **Families are never chased for a course they have withdrawn from.** The office settles what is left
  with them in person.

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
