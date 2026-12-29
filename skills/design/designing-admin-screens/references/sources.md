# Sources

Accessed December 29, 2026.

## Measured screens

The sizes come from working admin interfaces measured in December 2026: two click-through prototypes
and one desktop app that their owner judged pleasant to work in, set beside a web admin the same owner
rejected. A second web admin the owner likes was read from its source only: it opens all 16 of its forms
in a side panel, 400 to 700 wide, with tabs in the three biggest, and gives every report the same
filters, totals and export. The panel's 800 was measured on a real product editor at 1440 by 900: with a
table of five editable columns in it, the row names were cut at 760 and whole at 784. Rendered pages were measured in a headless browser at 1440 by 900, the others from their
stylesheets.

| Measure | Pleasant | Rejected |
|---|---|---|
| Table row | 44 | 57 to 65 |
| Table header | 32 to 37 | 48 |
| Cell padding | 12 | 16 |
| Navigation | about 230 to 240, with names | 64, icons only |
| Widths of settings pages | one | four |
| Focus on a field | the border's color | an outline 2 wide, 2 away |

They support the frame, the spacing and the focus treatment as one owner's judgment of real screens.
They are not a usability study, and the limit for four columns, 280 for each in a
window about 1728 wide, was chosen by drawing the settings page at each width. The structure of a
record's page was agreed with the design of a real order page that has payments, refunds and shipping. The rejected admin had a switch, a tooltip, a dialog and a side panel
among its components, and used each inconsistently, which is why the patterns are written down first.

The speeds and the curve were settled with frames from two builds of the same panel, 800 wide, in Chrome at
60 frames a second. With `cubic-bezier(.2, 0, 0, 1)` its largest jump in one frame was 197 pixels opening in
240 ms and 265 closing in 180 ms. With `ease` at 240 ms it is 123 both ways, with 13 frames between closed
and open.

## Standards

- [CSS UI 4, accent-color](https://www.w3.org/TR/css-ui-4/#widget-accent) requires the browser to
  keep a control legible and lets it substitute colors in other parts of the control. A headless
  Chrome drew black marks on a light pink accent, which is the trap in the skill.
- [MDN, :focus-visible](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible) says focus is
  indicated on a text box that needs typing, and generally not on a clicked button. A shared
  `:focus-visible` ring therefore shows when a field is clicked.
- [WCAG 2.2, Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) asks for a
  visible indicator and names a border as one way. It does not require a ring.
- [WCAG 2.2, Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
  asks for 3:1 for a control's edge and its focus indicator, and warns that a focus change made only of
  a background color fails. The edge changes as well as the tint for that reason. A field's edge at rest is about
  1.7:1 here, below what this asks for: a softer edge is the owner's choice. Labels that are always in view, and strong
  edges on hover, focus and errors, have to make up for it. A project that must meet WCAG 2.2 AA sets `--edge` and
  `--edge-box` darker.
- [WCAG 2.2, Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
  asks for 4.5:1 for normal text.
- [WCAG 2.2, Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)
  asks that a tooltip can be dismissed, pointed at, and stays until the person leaves it.
- [ARIA Authoring Practices, Switch](https://www.w3.org/WAI/ARIA/apg/patterns/switch/) keeps a switch
  for two states and says to choose the role that fits the design and meaning. Using a switch for a
  setting and a checkbox for picking from a set is this skill's choice within that.
- [shadcn/ui, introduction](https://ui.shadcn.com/docs), read 29 December 2026, calls itself "not a component library"
  but "how you build your component library": its parts are copied into the project and changed there. That
  is why this skill can start from them and still set its own sizes, focus and motion.
- [ARIA Authoring Practices, Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/),
  read 29 December 2026, describes the roving tabindex: one element of a group has `tabindex="0"`, so the
  group is one tab stop. The list works that way.
- [ARIA Authoring Practices, Listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/), read 29 December 2026,
  has Space change the selection and Shift with an arrow extend it. Applying that to a table's rows is this
  skill's choice, and it was not tried with a screen reader.
- [Sonner, Toaster](https://sonner.emilkowal.ski/toaster), read 29 December 2026, shows three toasts by default and
  expands them on hover. Keeping a note with Undo in view, whatever its age, is this skill's own rule.
