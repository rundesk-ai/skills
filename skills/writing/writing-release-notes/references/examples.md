# Examples

A fictional photo app, Lumen, moving from v3.2.0 to v3.3.0.

## From the commit range to the inventory

The range, as `git log --oneline v3.2.0..v3.3.0` shows it:

```text
c9  chore: upgrade image library, bump lint rules
c8  feat: shared albums take comments (#212)
c7  Revert "feat: map view for places (#205)"
c6  perf: cache thumbnail metadata on open (#209)
c5  fix: shared album link 404s when album renamed (#208)
c4  refactor: move sync into its own worker (#207)
c3  feat: map view for places (#205)
c2  feat: smart albums (#204)
c1  feat: share an album with a link (#201)
```

Reading the net diff and the code at both ends turns that into:

| Lead | What the diff and code show | Decision |
|---|---|---|
| c1, c5, c8 | Album menu has **Share link**; anyone with the link sees the album and can comment. Renaming no longer breaks the link. | **Headline**: one change, link sharing with comments. c5 fixes a bug c1 introduced; v3.2.0 has no link sharing, so no customer ever had it. No fix line. |
| c2 | Smart albums code is merged, but `smart_albums` defaults to `false` and no menu reaches it. | **Out**: not released. |
| c3, c7 | Map view added, then reverted. The net diff holds nothing of it. | **Out**: never reached anyone. |
| c6 | `bench/open-library.md`: a 50,000-photo library opens in 2.1 s, down from 9.4 s (median of 10). | **Improvement**, with the measured number. |
| c4 | Sync moves to a background worker. No behavior change a customer can see. | Folds into one internal line, since the owner wants the work visible. |
| c9 | The image library upgrade fixes HEIC photos from newer phones importing as blank tiles (its release notes say so; verified on a sample). | **Fix**: a customer symptom, though the commit called it a chore. |
| c9 | Lint rules. | **Out**: internal. |

The commit messages misled twice: "feat: smart albums" reads as shipped and is not, and "chore:
upgrade image library" hides the fix customers will notice most.

## Bad notes, written from the commit log

This is what an agent writes from the commit messages alone, and it is the draft to recognize and
refuse:

> ## Lumen 3.3.0
>
> We're excited to announce Lumen 3.3.0, packed with powerful new features!
>
> - **Smart albums:** Lumen now automatically organizes your photos into smart albums.
> - **Map view:** Explore your photos on an interactive map.
> - Added album link-sharing functionality (#201).
> - Fixed shared album link returning 404 when the album is renamed (#208).
> - **Comment on them, too.** Shared albums now support comments (#212).
> - Implemented thumbnail metadata caching for improved performance.
> - Refactored sync into a dedicated worker for better maintainability.
> - Upgraded image library and updated lint rules.
> - Various bug fixes and performance improvements.

What is wrong with it, line by line:

- **The opening performs instead of telling.** "Excited", "packed" and "powerful" say nothing a
  customer can use; the first line should be the best change itself.
- **Two features nobody can use.** Smart albums sit behind a flag that is off, and the map view was
  reverted. Customers go looking for both, cannot find them, and stop trusting the notes.
- **One change split into three lines.** Link sharing, its rename fix and its comments are one new
  thing. The rename fix describes a bug no customer ever had, because sharing did not exist in
  3.2.0.
- **A line that leans on the one before.** "Comment on them, too" names nothing: a customer who
  reads only that bold line cannot tell what "them" is. Each line names its own subject.
- **The work, not the effect.** "Thumbnail metadata caching" and "a dedicated worker" are the
  team's words. The customer's version is "a 50,000-photo library opens in two seconds, down from
  nine", from the benchmark in the change.
- **The fix customers will feel most is missing.** The image library upgrade cures blank HEIC
  tiles, and the chore line hides it beside lint rules.
- **The catch-all ends it.** "Various bug fixes and performance improvements" tells a customer
  whose bug was fixed nothing at all.
- **Ticket numbers and "functionality"** belong to the team's tracker and vocabulary, not the
  customer's.

## Short notes

> ## What's new
>
> - **Share an album with a link.** Pick **Share link** from an album's menu, and anyone you send
>   it to can see the photos and leave comments, no account needed.
> - **Big libraries open fast.** A library of 50,000 photos opens in about two seconds, down from
>   nine.
>
> ## Fixes
>
> - HEIC photos from newer phones import properly, instead of showing as blank tiles.

Sixty-one words, one sentence an item. The sync rebuild is left for the full list, because no
customer would miss it here.

## Full list

> ## What's new
>
> - **Share an album with a link.** Pick **Share link** from an album's menu, and anyone you send
>   it to can see the photos and leave comments, no account needed.
>
> ## Improvements
>
> - A library of 50,000 photos opens in about two seconds, down from nine.
> - Sync now runs in the background, separate from the rest of the app, and we rebuilt it so it is
>   easier to improve and harder to break.
>
> ## Fixes
>
> - HEIC photos from newer phones import properly, instead of showing as blank tiles.

## Grouping a run of polish

**Draft**, from a later release with many small changes:

> - The sidebar scrolls smoothly in long album lists.
> - Settings opens without a flash of empty panels.
> - The album menu's items are in a clearer order.
> - Thumbnails no longer flicker when the window is resized.
> - The scrollbar in the photo grid is a little wider.
> - Fixed a wrong date in the footer of printed contact sheets.
> - Fixed the Share dialog opening behind the window on a second display.

**Rewrite:**

> - Smoother scrolling and resizing in the sidebar, the photo grid and Settings.
> - Fixes for printed contact sheets and for dialogs on a second display.

Seven lines of equal weight became two that name their areas, so the headline above them is still
the first thing read. Had customers reported the Share dialog bug, it would keep its own line and
say what they saw.

## Cutting a headline that became a manual

**Draft:**

> - **Albums: share your photos with anyone.** Open an album and click the **⋯** menu, then choose
>   **Share link**, or press ⌘⇧L. A dialog opens where you can copy the link, choose whether people
>   can comment, set the link to expire after 1, 7 or 30 days, and pick a cover photo. Links work in
>   any browser at 50% to 200% zoom. Renaming an album keeps its link. Comments show in the sidebar,
>   newest first, and you can delete any comment from the **⋯** beside it.

**Rewrite:**

> - **Share an album with a link.** Pick **Share link** from an album's menu, and anyone you send
>   it to can see the photos and leave comments, no account needed. [Sharing options →]

What changed: the payoff leads, and only the one control a customer needs to start stays in.
Expiry, covers, shortcuts and comment management move to the linked help page, where someone who
wants them will look. "Renaming an album keeps its link" goes entirely: it was a fix made during the
build, and no customer ever saw it break.
