# Charts

Read this before drawing a chart. **A diagram draws how something works; a chart draws how much.** Charts
are fenced `mermaid` blocks, like [diagrams](flowcharts.md), and the first word of the block names the
kind. GitHub and Rundesk both draw them, and a block that does not parse shows its error instead; the
docs check does not parse charts, so open the page to see one draw.

## When

- **Draw when the shape is the point**: a rise over twelve months, one share dwarfing the rest, two runs
  crossing. Those are seen in a drawing and counted out of a table. A reader who wants the values wants a
  [table](tables.md).
- **A table is the default.** It is searched, read aloud, copied and compared row by row; a chart is none
  of those. Draw one when what it shows survives being described in the sentence above it.
- **Three or four numbers are a sentence.** "Two in three requests succeed" needs no drawing.
- **One question per chart**, said in the sentence that introduces it, and about four series at most.
  Past that, the legend is the work and the drawing is decoration.
- **Never chart a figure that changes faster than the page**, such as this week's count: it is wrong the
  day after, and nothing on the page says so. Docs state what the system does, not live metrics.

## Kind

| The question is about | Draw | Mermaid |
|---|---|---|
| A figure across an ordered run (months, releases, sizes) | a bar or line chart | `xychart-beta` |
| The parts of one whole, at one moment | a pie chart | `pie showData` |
| A quantity splitting through stages | a flow | `sankey-beta` |
| Where things fall on two scales | a quadrant chart | `quadrantChart` |

- **Bars for counts that stand apart, a line for a run that continues.** A line says the space between
  two points means something, so a line across categories claims a trend that does not exist. One
  `xychart-beta` block can draw both, as a count and its running total.
- **A pie only for parts of one whole, five slices at most.** A reader compares angles far worse than
  lengths, and slices that do not sum to a whole are bars.
- **`xychart-beta` and `sankey-beta` are Mermaid's beta syntax**, and GitHub and Rundesk may run
  different Mermaid releases: open the page in both after writing one.

## Numbers

A chart is the only place on a page where a false figure looks authoritative, so its numbers are held to
more than the prose, not less.

- **Every number comes from the code, the stated requirements or an outside service's own
  documentation.** A figure that is about right, illustrative or remembered is not drawn.
- **The sentence introducing the chart states the figures that carry the point** (first, last, largest,
  the surprise) and cites them. The chart itself is not a citation.
- **A bar axis starts at zero.** A bar says "this much", and one cut off at the bottom says it wrongly. A
  line showing change may start elsewhere, and its axis says where.
- **Round to what a reader can feel**, and put the unit in the axis title, never in the numbers.

## Labels

- **The title is a noun phrase naming what is measured**: "Requests a month", not "How requests grew".
- **An axis title names the quantity and its unit**: "Requests", "Size in MB".
- **Name every part as the page does**, with the case a name the software owns has, no abbreviations,
  every label quoted so a comma or colon cannot break the chart.
- **Never set colors** in the block (no `%%{init}%%` theme line), and never let color carry meaning: the
  chart is drawn in each viewer's theme, and a series is named by its label, never "the blue one".

## On the page

- **Introduce it with a complete, cited sentence**, and put the chart straight after.
- **Give it `accTitle` and `accDescr`.** For a chart, the description is the whole content for a reader
  using a screen reader, so it carries the figures at each end, not only the subject.
- **The prose still holds the point**, so an agent reading the raw file and a search for the number both
  find it.

## Worked example

A first draft, as one often looks:

```mermaid
xychart-beta
    title "Data"
    x-axis [1, 2, 3, 4]
    y-axis 100 --> 400
    line [120, 180, 240, 380]
```

- **Title:** "Data" names nothing; the reader cannot tell what is counted.
- **Axes:** no unit on the values, and the run is labeled 1 to 4 rather than by what those points are.
- **Baseline:** the axis starts at 100, so the last point looks far more than three times the first.
- **Kind:** a line across four separate counts claims a trend between them.
- **Nothing accessible**, and no cited sentence above it: a reader who cannot see it gets nothing.

The same count, drawn to these rules:

````markdown
Requests rose from 120 in January to 380 in April.[^requests]

```mermaid
xychart-beta
    accTitle: Requests a month
    accDescr: Requests rose each month, from 120 in January to 380 in April.
    title "Requests a month"
    x-axis ["Jan", "Feb", "Mar", "Apr"]
    y-axis "Requests" 0 --> 400
    bar [120, 180, 240, 380]
```

[^requests]: [`monthly_requests()`](../../src/stats.ts) counts requests by calendar month from the
    request log.
````

## Last pass

1. **Cover the chart and read the page.** The point it made is still in the sentence above it, cited.
2. **Read every number against its source**, as the prose is read.
3. **Read only the labels.** The title names what is measured, each axis its quantity and unit.
4. **Ask what a table would have cost.** If the answer is nothing, write the table.
5. **Read the `accDescr` alone.** It leaves a reader who never sees the drawing knowing what it showed.
6. **See it draw**, in Rundesk, on GitHub or in any Mermaid renderer, because nothing else parses it.

## Sources

- Mermaid — [XY chart](https://mermaid.js.org/syntax/xyChart.html),
  [Pie chart](https://mermaid.js.org/syntax/pie.html),
  [Sankey](https://mermaid.js.org/syntax/sankey.html) and
  [Quadrant chart](https://mermaid.js.org/syntax/quadrantChart.html): the syntax of each chart, and which
  Mermaid marks as beta.
- William Cleveland and Robert McGill — [Graphical Perception](https://www.jstor.org/stable/2288400),
  Journal of the American Statistical Association 79 (1984): position along a common scale is judged more
  accurately than angle or area.
- Financial Times — [Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary):
  which chart suits which relationship.
- W3C — [Complex images](https://www.w3.org/WAI/tutorials/images/complex/): a short and a long
  description, available to every user.
