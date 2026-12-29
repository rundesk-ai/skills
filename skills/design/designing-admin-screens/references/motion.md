# Motion

A thing that opens, closes or changes place moves there, so that people see where it came from and where
it went. Open [panel.html](../assets/panel.html), press a row, close the panel, and press again halfway.
The transitions are in [admin.css](../assets/admin.css), under Motion.

## Speeds

One curve for everything: `cubic-bezier(.25, .1, .25, 1)`, which CSS calls `ease`. Three speeds, as tokens:

| Token | Time | For |
|---|---|---|
| `--quick` | 120 ms | color, hover, help, menus, check marks |
| `--move` | 180 ms | dialogs, notes, switches, folds, a footer that comes in, two bars that change places |
| `--slide` | 240 ms | what travels far: a side panel, the phone navigation, the navigation changing size |

Closing takes the next shorter speed. What travels far takes 240 both ways: 800 pixels in 180 ms is a
flick, not a slide.

## What moves, and how

| Thing | In | Out |
|---|---|---|
| Side panel | slides in from the right, its shade fading in | back to the right |
| Phone navigation | slides in from the left | back to the left |
| Dialog | fades in and rises 8 | the same way back |
| Menu | fades in and drops 4 from its button | the same way back |
| Note | fades in and rises 8; the stack fans out and folds back | the same way back |
| Fold: children in the navigation, a row or a notice that opens in place | grows to its height | shrinks back |
| Footer that comes in | slides up from the bottom edge | back down |
| Paging and the selection's bar | one fades out, then the other in, in one place and within 180 | the same |

- **Closing counts as much as opening.** Nothing that slid in may vanish.
- When the navigation changes size, the content beside it moves with it. What swaps between the sizes fades
  in where it will rest, and doesn't fly there.
- When a fold in the navigation closes, the parent's gray comes in as the children go.

## What stays still

- The list behind a panel or a dialog, and headings, columns and bars.
- Everything while a page loads. A panel that its address opens is there at once.
- Focus: it shows at once, with no transition.
- No bounce, no delay, no row after row coming in.

## Never make anyone wait

A press works at once, also while something still moves. A second press turns the movement around from where
it is. Use transitions for that, not keyframe animations, which start over from the beginning.

## Reduced Motion

Under `prefers-reduced-motion: reduce` nothing travels or grows, and a stack of notes fans out with no movement. A fade of 120 ms may stay.

## Traps

- **A panel or menu vanishes instead of sliding out.** `display: none` takes it away at once. For a `dialog`
  or a popover, let `display` and `overlay` take part with `allow-discrete`, and give the way in with
  `@starting-style`.
- **A bar fades in whenever a page opens.** `@starting-style` also counts the first paint. Keep such a bar in
  place with `visibility: hidden` and leave the rule out.
- **A dialog that fixes its own top edge lands too low.** A position read right after opening includes the
  offset it starts from. `offsetTop` leaves transforms out.
- **Focus doesn't enter the phone navigation.** A part that is still hidden when the movement starts can't take
  it. Let `visibility` change at once on the way in, and at the end on the way out.
- **A press goes nowhere while a dialog leaves.** Give it `pointer-events: none` as soon as it closes.

## Look at it

A still picture misses all of this. Record the position and the opacity in every frame while a thing opens
and closes, or film it. There are at least six frames between closed and open at 60 frames a second, and the
list behind has the same positions in all of them. Then press again halfway.
