# Examples

A fictional photo app, Lumen, moving from v3.2.0 to v3.3.0.

## From the commit range to the inventory

The range, as `git log --oneline v3.2.0..v3.3.0` shows it:

```text
c9  chore: upgrade image library, bump lint rules (closes #198)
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
| c4 | Sync is rewritten as a separate worker, with tests for each step. No behavior change a customer can see; the pull request says it is to keep sync reliable as features are added. | **One line** under Changes: substantial work on quality, named by its area and purpose. |
| c9 | The image library upgrade fixes HEIC photos from newer phones importing as blank tiles (its release notes say so; verified on a sample). Issue #198 is the customers' report of it. | **Fix**: a customer symptom, though the commit called it a chore. Cites #198. |
| c9 | Lint rules. | **Out**: internal. |

The commit messages misled twice: "feat: smart albums" reads as shipped and is not, and "chore:
upgrade image library" hides the fix customers will notice most.

## Bad notes, written from the commit log

Notes written from the commit messages alone read like this. Recognize the draft and rewrite it:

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
  nine", from the benchmark in the change, and "reworked photo sync behind the scenes".
- **The fix customers will feel most is missing.** The image library upgrade cures blank HEIC
  tiles, and the chore line hides it beside lint rules.
- **The catch-all ends it.** "Various bug fixes and performance improvements" tells a customer
  whose bug was fixed nothing at all.
- **"Functionality" is the team's word,** and a bare `(#201)` cites a pull request with no link to
  follow. The changelog links the issue a line closes, at the end of its line.
- **The fix line states the cure, not the bug.** The changelog's "Fixed HEIC photos from newer
  phones showing as blank tiles after import" names what customers saw, so the ones who hit it find it.

## Short notes

> ## What's new
>
> - **Share an album by link.** Anyone with the link can view the photos and comment, with no
>   account needed.
> - **Big libraries open fast.** A library of 50,000 photos opens in about two seconds, down from
>   nine.
>
> ## Changes
>
> - Reworked photo sync behind the scenes, to keep it reliable as new features are added.
>
> ## Fixes
>
> - Fixed HEIC photos from newer phones importing as blank tiles.

Sixty-one words, one sentence an item. The changelog below adds the issue links.

## Changelog

The default: every change customers will notice, each on its own line, saying what they
gained and ending on the issue it closes.

> ## What's new
>
> - Albums can now be shared by link with people who have no account. ([#201](https://github.com/example/lumen/pull/201))
>
> ## Changes
>
> - Improved opening time for a library of 50,000 photos to about two seconds, down from nine.
>   ([#209](https://github.com/example/lumen/pull/209))
> - Reworked photo sync behind the scenes, to keep it reliable as new features are added.
>   ([#207](https://github.com/example/lumen/pull/207))
>
> ## Fixes
>
> - Fixed HEIC photos from newer phones showing as blank tiles after import.
>   ([#198](https://github.com/example/lumen/issues/198))

The HEIC fix cites issue #198, the customers' report; the other lines cite their pull requests,
because no issue exists for them. The sync line says what was worked on and why, and claims no result.

## One noticeable fix per line in the changelog

**Draft**, from a later release:

> - Fixed an issue with dates.
> - Dialogs now open correctly.
> - Should fix the photo grid's scrollbar being too thin.

**Rewrite:**

> - Fixed a wrong date in the footer of printed contact sheets. ([#231](https://github.com/example/lumen/issues/231))
> - Fixed the Share dialog opening behind the window on a second display. ([#236](https://github.com/example/lumen/issues/236))
> - Changed the photo grid's scrollbar to be wider.

Each line now names what customers saw and where, so a customer who hit the bug finds the line.
"Should fix" became a change stated as done once the diff showed the wider scrollbar; had nothing
confirmed it, the line would go and the requester would hear why.

## Rare fixes, folded into their area

**Draft**, from a release whose diff also holds four fixes almost no customer could hit:

> - Fixed the date missing from printed contact sheets.
> - Fixed a photo uploading twice when two syncs started in the same instant.
> - Fixed a sync error when an album was deleted while its last photo was uploading.
> - Fixed a photo count off by one when two people deleted the same photo at the same moment.
> - Fixed a photo count not updating when an import was canceled on its last photo.

**Rewrite:**

> - Fixed the date missing from printed contact sheets.
> - Improved reliability of album sync.
> - Improved accuracy of photo counts.

Everyone who prints a contact sheet saw the missing date, so its fix keeps its own line. The other
four describe cases that leave a customer asking "really, that's what you fixed?", so each area gets
one short line and no condition. "Minor fixes." would be too broad: it names no area.

## Internal work, with its reason

A rebuild made for a reason customers feel says that reason, taken from the work's pull request or
issue. Other substantial work on quality shares one or two lines that name its areas and purpose.

| Not this | This | Why |
|---|---|---|
| Rebuilt how Lumen stores albums. | Rebuilt how Lumen stores albums to stop a crash during a save from losing album order. | The what alone tells a customer nothing |
| Refactored the sync engine and cached its file list. | Rebuilt the sync engine to cut a full sync of 50,000 photos from twenty minutes to four. | The technique leads, and the measured gain is missing |
| Split the import module, removed duplicate sync code and decoupled the album store. | Reworked photo import, sync and albums behind the scenes, to keep them reliable as new features are added. | Techniques only the team knows, where one line can name the areas and the purpose |
| Raised test coverage from 40% to 75%. | Expanded the automatic tests that every new version has to pass, to catch more problems before a release. | A figure customers can't use, with no purpose |
| Refactored the code, so Lumen is more stable and crashes less. | Reworked the photo editor behind the scenes, to keep it stable as it grows. | Claims a result nobody measured |
| Tidied two helper functions and updated lint rules. | No line. | Too small to tell customers about |
| Rebuilt the photo database to prepare for syncing between devices. | Reworked how photos are stored behind the scenes, to keep libraries reliable as they grow. | Announces a feature customers cannot use; the pull request also gives the reason kept here |
| Improved stability with a rewritten thumbnail cache. | Rebuilt how thumbnails are stored to stop blank tiles after a library moved to another drive. | "Improved stability" claims a result with no problem named, and the mechanism leads |

## Real changelog lines

Read these before writing a changelog: they show the line rules at a real changelog's length. They
show wording only: a fix almost nobody would hit folds into its area's line instead.

**Good lines, quoted from Factorio's published changelogs:**

| Line | What it shows |
|---|---|
| Fixed a crash when closing the game while Technology GUI and Factoriopedia were both open. | A crash, then the one exact action that triggered it |
| Fixed that pipette didn't use the quality of things marked for upgrade. | "Fixed that X didn't Y": the failure in the past tense |
| Fixed texture seams in space platform background planet shader which were visible on some graphics driver configurations. | A true scope fact, kept |

**Rewritten lines, from a desktop app's published notes:**

| Published | Rewrite | What was wrong |
|---|---|---|
| Added **Run now** while other runs of a routine with several steps are still going, each with its own focus. | Routines can now run several times at once. | A button and a condition, with no sign of what people can now do |
| Changed what Rundesk tells agents, so an agent creates or changes a project, workspace or page in Pages only when you asked. | Changed the instructions given to Rundesk agents to allow a project, workspace or Pages change only on request. | Software as a speaker, a "so" tail, and "you" |
| Fixed a reply from an integration you connected being able to crash Rundesk. | Fixed a crash when a connected integration sent a deeply nested reply. | The failure buried in "being able to", and "you" |
| Fixed an agent you asked to put something in its notes writing it in your Pages instead of the note beside the agent. | Fixed an agent writing to Pages instead of its own note when asked to update its notes. | The reader as the actor |
| Fixed an error, "the sessions changed meanwhile; try again", and a lost order when an agent or terminal was dragged within five seconds of archiving another. | Improved reliability of reordering agents and terminals. | A case almost nobody hits, described in full |
| Fixed a freeze when a connected integration sent a reply built to slip past the parser's nesting limit. | Fixed a freeze when a connected integration sent a malformed reply. | The mechanism, and a reply given an intent |
| Added a question before quitting Rundesk or archiving a working agent, naming what is still at work; turn it off with **Confirm before stopping work in progress** in Settings › General. | Added a confirmation before quitting Rundesk or archiving a working agent that lists what is still running. | An instruction to the reader, and a setting that is only part of the change |

## Lines that show what customers gained

The drafts repeat mistakes found in published notes, moved to Lumen. The rewrites open in different
ways, because each is the plainest sentence for its change. A fact the draft lacks came from the issue.

| Kind | Draft | Rewrite | What was wrong |
|---|---|---|---|
| A button | Added **Move to** to the album menu. | Added the ability to move an album to another library. | The button, not what it does |
| A view | Added a **Duplicates** view to the Library sidebar, for finding and deleting copies of the same photo. | Copies of the same photo can now be found and deleted, in **Duplicates** in the Library sidebar. | The view leads; its name stays because customers have to look for it |
| A setting | Added a **Wi-Fi only** setting to Settings › Sync. | Sync can now be limited to Wi-Fi. | The setting, not what customers now control |
| A tool for agents | Added `album_export` to the tools for AI agents. | AI agents can now export albums. | A tool's name for what agents can do |
| A limit lifted | Raised the shared-album member maximum from 10 to 100. | An album can now be shared with 100 people, up from 10. | The limit, not what customers can now do |
| Several controls | Added a **Library** toggle to an album's window. / Added `shared_albums` to the API's album list. | One album can now be used in several libraries. | One change split by its controls |
| A new thing | Implemented dark mode support. | Added a dark theme. | The team's work |
| A question | Quitting Lumen during an import now asks first and tells you what is still running. | Quitting during an import now shows a confirmation that lists the imports still running. | Software that asks and tells, and "you" |
| A fix | Fixed the retry when uploading to an album. | Fixed photos missing from an album after the connection dropped during an upload. | The part that was repaired, not what went wrong |
| A fix | Fixed your albums closing when you switched the sidebar to Places. | Fixed open albums closing after the sidebar switched to Places. | The reader as the subject |
| A fix | Fixed thumbnails sometimes not updating. | Fixed that thumbnails didn't refresh after a photo was edited in another app. | No condition, so no customer recognizes the bug |

## Grouping a run of polish, in short notes

**Draft**, from a later release with many small changes:

> - The sidebar scrolls smoothly in long album lists.
> - Settings opens without a flash of empty panels.
> - The album menu's items are in a clearer order.
> - Thumbnails no longer flicker when the window is resized.
> - The scrollbar in the photo grid is a little wider.
> - Fixed a wrong date in the footer of printed contact sheets.
> - Fixed the Share dialog opening behind the window on a second display.

**Rewrite:**

> - Improved scrolling and resizing in the sidebar, the photo grid and Settings.
> - Fixed wrong dates on printed contact sheets and dialogs hiding on a second display.

Seven lines of equal weight became two that name their areas, so the headline above them is still
the first thing read. Had customers reported the Share dialog bug, it would keep its own line and
say what they saw. The changelog keeps all seven lines.

## Cutting a headline that became a manual

**Draft:**

> - **Albums: share your photos with anyone.** Open an album and click the **⋯** menu, then choose
>   **Share link**, or press ⌘⇧L. A dialog opens where you can copy the link, choose whether people
>   can comment, set the link to expire after 1, 7 or 30 days, and pick a cover photo. Links work in
>   any browser at 50% to 200% zoom. Renaming an album keeps its link. Comments show in the sidebar,
>   newest first, and you can delete any comment from the **⋯** beside it.

**Rewrite:**

> - **Share an album by link.** Anyone with the link can view the photos and comment, with no
>   account needed. [Sharing options →]

What changed: what customers can do leads, and the controls go.
Expiry, covers, shortcuts and comment management move to the linked help page, where someone who
wants them will look. "Renaming an album keeps its link" goes entirely: it was a fix made during the
build, and no customer ever saw it break.
