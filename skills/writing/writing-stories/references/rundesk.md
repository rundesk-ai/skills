# Rundesk

Read this when the story is in a Rundesk project's Pages: the writer speaks of Pages, sheets,
chapters or Reader view, or you have Rundesk's Pages tools. None of it is needed elsewhere; every
rule in the skill holds without it.

**Rundesk's own guidance is the authority.** Before you read or change anything in Pages, call
Rundesk's guide with the topic `pages`, and follow it where it differs from this page, which
describes Pages as they were on 2026-12-05.

## Where the story is

- **Rundesk keeps the writing in its own data, never in the project's folder.** You reach it only
  through the Pages tools, and your file tools find nothing. A folder of markdown that looks like
  the story is an export, a copy the writer made, so an edit there never reaches the story.
- **When the Pages tools refuse because Pages is off for the project,** tell the writer, who turns
  Pages on under Options in the project's Edit dialog. Don't go looking for files instead.
- **A sheet is one piece of the writing, usually a scene, and its name is its first line of text.**
  A chapter groups sheets and may hold chapters, which is how a part holds its chapters. Every
  sheet and chapter has an ID, a number the tools take. Name a sheet to the writer by its first
  line, never by its ID, which they never see.
- **Writing is the story, and Notes is the writer's own material.** Reader view, the exports and
  the word counts read Writing in order and leave Notes out. Notes hold research, outlines and
  character sheets, so they are the reference material of workflow step 1: the truth for names and
  facts, read before the edit, and never edited as story or counted as chapters. The writer sees a
  chapter of Notes as a folder.

## Read before you edit

1. **List the Pages** (`pages_list`) for both sections in reading order, with each sheet's and
   chapter's ID.
2. **Read the writing in reading order** (`pages_read_all`, which comes in batches, or one chapter
   by its `chapter_id`), because the style and the facts the workflow asks for are in the sheets
   around the one you edit. Read the notes the same way with `section: notes`.
3. **Find a passage by its words** (`pages_search`), which gives each line they are on with its
   sheet's ID.
4. **Read the sheet you will edit** (`pages_read`) for its markdown, its version and its page
   settings.

A line in `<!-- … -->` is the writer's note to themselves. It never shows in Reader view, the PDF
or the counts, so it is neither story to edit nor an error to remove.

## Save the smallest edit

The writer may be typing in the same sheet while you work, so the way you save decides whether
their words survive.

- **A small edit is a patch** (`pages_patch`): it replaces a few exact words found once in the
  sheet, or adds text before or after them, needs no version, and never goes over what the writer
  is typing elsewhere in the sheet. Use it for every proofread fix, every settled inconsistency and
  each accepted line edit, one patch per edit, so each one can be listed and undone.
- **A whole-sheet save** (`pages_write`) puts new text over the version you read. Keep it for an
  edit that changes most of the sheet, such as a cut to half. Rundesk refuses it when the writer
  changed the sheet since you read it: read the sheet again and make the edit on the new text,
  never send the old text a second time.
- **A tool that saves at once does not make an edit approved.** [Showing changes](../SKILL.md#showing-changes)
  still decides what is applied and what stays a suggestion in the report.

## Change the structure with the Pages tools

- **Reorder with the move tool** (`pages_move`): a sheet or chapter goes into a chapter or to the
  top level, just before another or at the end. Moving one between Writing and Notes takes it into
  or out of the story the reader gets, so do that only when the writer asks.
- **A new scene is a new sheet** (`pages_create`) in its chapter, at its place in the order,
  holding the writer's words and nothing else. For a new chapter, make the chapter, then its sheets
  in it.
- **The chapter title a reader sees is a heading in the text.** Reader view and the exports print
  the heading on the first line of the chapter's first sheet (`# The Arrival`) and never the
  chapter's name in the list. To retitle what the reader sees, patch that heading; the rename tool
  (`pages_rename`) changes only the chapter's name in the list. A sheet has no name apart from its
  first line.
- **The sheets of a chapter run on as one text,** so a scene break between two sheets is a line in
  the text, at the end of the earlier sheet, in the marker the writer already uses (`***`).
- **A chapter's first sheet already starts a new page,** a third of the way down, and so does a
  sheet at the top of Writing. When the writer wants a chapter to open on a new page, the answer is
  where the sheet sits; never type a page-break marker into the text.
- **Page settings change only when the writer asks** (`pages_setting`, one setting at a time):
  page breaks, where the text sits, alignment, the page number, a background image and its fit.
  Pages have no title, author or running header to set: the writer's title page is a sheet they
  write.
- **A footnote and its note stay in one sheet.** A reference (`[^1]`) and its note (`[^1]: …`) pair
  only inside the same sheet, so when you split a sheet or move a passage to another, move each
  note with its reference, or the reference prints with nothing answering it.
- **Delete, and export to files, only when the writer asks.** A deleted sheet or chapter can be
  brought back (`pages_restore`), and an export (`pages_export`) writes a new folder of markdown
  files in the project and changes nothing in Pages. Bringing markdown into Pages is the writer's
  own Import.
