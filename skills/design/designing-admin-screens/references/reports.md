# Reports and charts

Open [report.png](../assets/report.png) and use [report.html](../assets/report.html): point at the chart, filter
by "Website", then open a day.

People check a report, compare it and act on it. So one page answers one question, and the chart and the table show
the same rows.

## The page

- **A report is a fixed page,** named after its question, such as "Sales by day". Build a report builder or saved
  views only when the project asks for them.
- **The second bar holds the period** at the left. Every other filter opens from one Filter button at the right,
  because filters that nobody is using take the space the numbers need. What is on stands beside the button in
  words, each with a cross that takes it off. Keep all of it in the address. Where people
  need And and Or, the same button opens rows of conditions, with the count they would give and Apply.
  A count on its way keeps the old number in gray, with a spinner beside it.
- **The chart stands above, the table below.** The chart goes from inset to inset, the table from edge to edge. Draw
  both from the same rows, so that they can't disagree.
- **With only one period** the bar says it in words, such as "2026 beside 2025".
- **One chart for one question.** Several charts side by side make people hunt for the one that answers. A second
  question is a second page. When the question has several measures, such as revenue and deliveries, a small select in
  the place of the chart's name switches the chart, and the table shows them all.
- **Export,** when the brief asks for it, gives every row the filters match, not just this page. It is an ordinary
  button, not a filled one.

## Which chart

| The question | Draw |
|---|---|
| How did it go over time? | a line, its area lightly tinted for an amount such as revenue |
| Better than last month? | the same line, with the earlier period in gray under it |
| Which is bigger? | bars; lying down when the names are long, with the number at each end |
| How does a whole divide? | the five largest parts and the rest as one, each with its name, amount and share |
| One number | the number itself, in a dashboard's band of figures |

Leave out sparklines: a line with no numbers can't be read or checked.

## Drawing it

Use the charts of the project's kit, or its chart library, such as shadcn/ui's charts. With neither, use
[chart.js](../assets/chart.js), which draws lines only.

- **It answers the pointer.** Pointing anywhere marks the nearest point and shows its name and full numbers beside
  it. From the keyboard the arrow keys do the same, and a screen reader hears it.
- **It fills its space:** 240 high, with no box around it and no empty margin.
- **Zero is on the axis,** with about four round steps, short and with their unit, such as $1.2K or 40%. The full number is under the pointer.
  Only light horizontal lines stand behind.
- **The line goes through every point and never past one.** A soft curve may not rise above or sink below the two points
  it joins, or it shows values nobody had. When your library can't promise that, draw it straight.
- **One scale.** Two units on one chart suggest a link that may not be there. Draw two charts, or put one in the table.
- **Colors:** the brand first, at most five, and gray for what the others are compared with. A part keeps its color
  when a filter takes others away, so give each its own number. Check a brand's five for color blindness, because some brands put two too close.
- **Two lines or more have a legend** above the chart, next to what it measures. One needs none.
- **A period still running** says "so far", and is compared with the same days of the earlier one, or it reads as a
  crash.
- **A gap in the numbers is a gap in the line,** never a zero. Two periods of different length both show whole.
- **While new numbers load,** the old chart stays, a little faded: `aria-busy` on its place. With nothing to draw, one
  sentence stands in its place at the same height, so the table under it doesn't move.
- **From the keyboard** the zero line takes the accent color, because that is a chart's own edge.

## The table under it

- Totals stand in the last row, in weight 600, and cover every row the filters match, not just this page. The
  row stays in view at the bottom while the table scrolls. Round after adding, never before, or the sum doesn't add up.
- A row that sums up others opens in place to show what its figure is made of. An arrow before its name turns as it
  opens. What opens has the same columns, so each figure stands under its sum, also where it is a 1. It sits on the gray of the table's
  header. Several can stay open, so that two can be compared, and a row with nothing to show has no arrow. When a
  column can leave on a narrow window, the opened cell has to span one less at the same time.
