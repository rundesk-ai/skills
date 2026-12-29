# Navigation

Open [nav.png](../assets/nav.png): the three sizes and both kinds of layer, side by side.

## Size

| | Full | Compact | Mini |
|---|---|---|---|
| Width | 240 | 200 | 56 |
| Items | 32 high, icon and name | 28 high, icon and name | 32 high, icon only |
| Groups | a name at 12 in weight 600 and full ink, 20 above it and 4 below | the same, 16 above it | a short line |
| Account | name and role | name and role | initials in a circle of 28 |
| Use it for | every admin, at first | many sections people know well | people who work in one or two sections all day and want the width; any admin while a section's own column is open, or beside a record's sidebar in a window under 1400 |
| Who chooses | the default | the project | the project or the person, remembered for that person |

The brand bar and the account bar stay 56 in every size, so the lines still meet the header's and, where
a page has one, the footer's.

When the navigation is longer than the window, it scrolls without a scroll bar, because a bar takes 15 of its width.
Let its edge fade over 24 where the list goes on, and have the open page in sight on load.

In mini, show each name in a tooltip on the right, because above it would cover the next icon, on hover and on keyboard focus, and give each link its
name for assistive technology. Draw the tooltip outside the scrolling list, which would cut it off. A
count becomes a dot. A project can choose the number instead, cut off at 9+ or 99+, gray, or red where an approval
waits. Either way the tooltip holds the whole number.

## Layers

Start with one layer. Add a second only when a section's pages are different things that people move
between, and count the pages first.

| The section has | Use |
|---|---|
| 2 to 6 views of one thing, such as orders by status | tabs in the second bar, no layer |
| up to about 7 pages of its own | children in place, under the section |
| more than that, groups of its own, or it is Settings with more than one page | a second column |

- **Children in place** are as high as their parent, with no icons, and their names line up with the
  parent's name. Open the section the person is in, and keep the others as they left them; on
  the first visit they are closed. Pressing the section folds it, and opens no page. Leaving
  it never folds it, or the items below would jump away from the pointer. Until one of its pages
  is open it looks like any other item. The styles are in `admin.css`, under Children.
- **A second column** is 200 wide, on the navigation's own background, so that the two read as one navigation. The
  section's name stands at 14 in a 56 bar level with the header, after an arrow that leads out of the
  section, and there is no bar at its foot. One fine line stands between the two. While it is open the first
  column goes to mini by itself, with no button to change its size, and back to the person's size when they leave. Both change width in the same movement, so the page goes straight
  to its new place. On a phone, list the section's pages under it in the one navigation.
- **Stop at two layers.** What lies below goes into tabs or onto the record's page. Named groups inside a
  column don't count as a layer.

## Where you are

- The open page has the filled background, in whichever layer it sits.
- A parent with its children showing has its name in weight 600 and its icon in the brand color, with no
  fill, so only one item looks open.
- When its children close, the parent takes the fill as they shrink away.
- A section whose pages stand in the second column has only its icon in the brand color in the first, with no fill.

## What the project fills in

The sections, their groups and order, the icons, the brand at the top, and what stands at the foot. A
project can also put one thing people need everywhere under the brand, such as a switch between stores.
Show only sections that are built: a link
that leads nowhere costs trust in the others. A name in a table, too, links only to a page that is built.

A count beside a section is gray. It is a red badge only where something waits for a person's approval, and it goes
when nothing does.
