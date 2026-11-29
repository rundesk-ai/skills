---
title: designing-pdfs
subtitle: new designed PDFs built locally with ReportLab, with the pagination rules for tables, images and glyphs and the render-every-page check
intent: |
  designing-pdfs exists so that a printable document an agent produces is built on the local
  machine, survives pagination, and is approved only from a fresh render of every page.
---

**`designing-pdfs`** is the catalog's skill for producing a new designed PDF: a report, proposal,
invoice, handbook, certificate or other printable multipage document where layout, tables, images,
fonts, headers or footers matter.[^description] A PDF generated without an exception proves only
that a file was written: clipped text, orphan headings, missing glyphs and blank spill pages show
only when the pages are rendered and looked at.[^render][^fonts] designing-pdfs gives an agent a
local ReportLab build, pagination rules for tables, images and glyphs, and a check that renders
every page.[^description] The words inside the document belong to [writing-prose](writing-prose.md).[^prose]

## Scope

designing-pdfs covers a new PDF from the first decision about page size, audience and hierarchy to
the delivered file.[^artifact] designing-pdfs builds the document on the local machine, chooses the
ReportLab layer that fits its layout, handles fonts and pagination deliberately, then renders,
inspects and verifies the written file before delivering it.[^opening][^layer][^verify] The source
files the owner supplied stay as they are, and the output is a new file.[^opening]

## Neighboring work

designing-pdfs declines extracting from, merging, filling or editing an existing PDF.[^description]
The nearby work has one owner each:

| Work | Owner |
|---|---|
| Extracting from, merging, filling or editing an existing PDF | no skill in the catalog[^description][^manifest] |
| The prose of a report, proposal or handbook | [writing-prose](writing-prose.md)[^prose] |
| A logo, icon or illustration the document shows | [designing-assets](designing-assets.md)[^assets] |
| The Python of the build script itself | [using-python](using-python.md)[^python] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-pdfs builds the PDF entirely on the local machine, uploads neither the source material nor the finished document to a conversion service, and preserves the owner's source files, writing a new output. | [Create PDFs](../../skills/design/designing-pdfs/SKILL.md#create-pdfs) | Not yet measured |
| R2 | designing-pdfs settles the page size, audience, content hierarchy, brand colors or fonts and the final filename before coding, uses a restrained document system when they are absent, and writes each heading and table column header so it names its content when read alone. | [Establish the artifact](../../skills/design/designing-pdfs/SKILL.md#establish-the-artifact) | Not yet measured |
| R3 | designing-pdfs checks the local toolchain first, and names a missing dependency and asks before changing the machine. | [Establish the artifact](../../skills/design/designing-pdfs/SKILL.md#establish-the-artifact) | Not yet measured |
| R4 | designing-pdfs uses Platypus flowables for documents that flow across pages, page templates and frames for distinct page regions, and the canvas only for fixed-coordinate pieces such as certificates or labels. | [Choose the right ReportLab layer](../../skills/design/designing-pdfs/SKILL.md#choose-the-right-reportlab-layer) | Not yet measured |
| R5 | designing-pdfs escapes untrusted or literal text before inserting it into a `Paragraph`, which reads its text as markup. | [Start from a flowing document](../../skills/design/designing-pdfs/SKILL.md#start-from-a-flowing-document) | Not yet measured |
| R6 | designing-pdfs registers and embeds a licensed TrueType or OpenType font for accented, non-Latin or symbol text, and renders a page of representative characters early to catch missing glyphs. | [Handle fonts and glyphs deliberately](../../skills/design/designing-pdfs/SKILL.md#handle-fonts-and-glyphs-deliberately) | Not yet measured |
| R7 | designing-pdfs repeats table headers across pages, sizes columns from the frame, wraps cell text, keeps a heading with the content after it, never wraps unbounded content in `KeepTogether`, and preserves image aspect ratio. | [Make complex elements survive pagination](../../skills/design/designing-pdfs/SKILL.md#make-complex-elements-survive-pagination) | Not yet measured |
| R8 | designing-pdfs renders every page after every meaningful layout change, inspects each one for clipped text, orphan headings, blank pages, collisions and grayscale legibility, and revises until the latest render shows no defect, never approving an older render. | [Render, inspect, and revise](../../skills/design/designing-pdfs/SKILL.md#render-inspect-and-revise) | Not yet measured |
| R9 | designing-pdfs reopens the final file and checks its page count, page size, metadata and text canaries, and confirms that no placeholder copy, private local path or unintended personal metadata remains and the filename and location are exactly what the owner asked for. | [Verify the written artifact](../../skills/design/designing-pdfs/SKILL.md#verify-the-written-artifact) | Not yet measured |
| R10 | designing-pdfs keeps working files in a task-specific temporary directory and delivers only the final PDF and any source script the owner asked to keep, removing rendered pages and other intermediates. | [Establish the artifact](../../skills/design/designing-pdfs/SKILL.md#establish-the-artifact), [Verify the written artifact](../../skills/design/designing-pdfs/SKILL.md#verify-the-written-artifact) | Not yet measured |
| R11 | designing-pdfs loads for a new designed PDF such as a report, proposal, invoice, handbook or certificate, and stays out of extracting from, merging, filling or editing an existing PDF. | [SKILL.md description](../../skills/design/designing-pdfs/SKILL.md) | Not yet measured |

## Protected requirements

designing-pdfs protects five requirements: two privacy rules, a guard on the machine it runs on, a
guard on untrusted text, and the trap the skill teaches.

- **R1, a local build.** designing-pdfs' opening gives the reason: the content is often private, and
  a local build is reproducible.
- **R9, no private metadata.** Verify the written artifact gives the rule, with no separate reason:
  document properties do not expose private local paths or unintended personal metadata.
- **R3, ask before changing the machine.** Establish the artifact gives the rule, with no separate
  reason: a missing dependency is named, and the owner is asked before the machine is changed.
- **R5, untrusted text escaped.** Start from a flowing document gives the reason: `Paragraph` reads
  all inserted text as markup, so untrusted or literal content is escaped first.
- **R8, a fresh render of every page.** Render, inspect, and revise gives the reason: generating
  without an exception proves only that a PDF file was written, and Verify the written artifact adds
  that text extraction is no evidence that layout is correct.

## Benchmark history

designing-pdfs' results are listed in
[Benchmark history](../reports/benchmarks.md#designing-pdfs); no benchmark has been recorded, and the
catalog holds no benchmark cases for the skill.[^status]

## Known gaps

designing-pdfs has never been measured: every requirement, R1 to R11, is marked Not yet measured,
because the catalog holds no benchmark cases and no result for the skill.[^status] R11's exclusion
has no neighbor in the catalog to route an existing-PDF request to.[^manifest]

[^description]: [SKILL.md, description](../../skills/design/designing-pdfs/SKILL.md) loads the skill
    for a new designed PDF where layout, tables, images, fonts, headers or footers matter, supplies a
    local ReportLab build, pagination rules and a render-every-page check, and declines extracting
    from, merging, filling or editing an existing PDF.
[^opening]: [SKILL.md, opening](../../skills/design/designing-pdfs/SKILL.md#create-pdfs) builds the
    PDF on the local machine, uploads nothing to a conversion service because the content is often
    private, and preserves the owner's source files.
[^artifact]: [SKILL.md, Establish the artifact](../../skills/design/designing-pdfs/SKILL.md#establish-the-artifact)
    settles the page size, audience, hierarchy, brand and filename before any code.
[^layer]: [SKILL.md, Choose the right ReportLab layer](../../skills/design/designing-pdfs/SKILL.md#choose-the-right-reportlab-layer)
    assigns Platypus, page templates or the canvas by layout.
[^fonts]: [SKILL.md, Handle fonts and glyphs deliberately](../../skills/design/designing-pdfs/SKILL.md#handle-fonts-and-glyphs-deliberately)
    warns that missing glyphs appear as black squares or blank space that text extraction may not
    reveal.
[^render]: [SKILL.md, Render, inspect, and revise](../../skills/design/designing-pdfs/SKILL.md#render-inspect-and-revise)
    says a build without an exception proves only that a file was written, and lists the defects to
    find on every rendered page.
[^verify]: [SKILL.md, Verify the written artifact](../../skills/design/designing-pdfs/SKILL.md#verify-the-written-artifact)
    reopens the final file, checks it, and delivers only the PDF and any script the owner keeps.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for prose a
    person reads, reports and proposals included.
[^assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) loads for
    logos, icons, illustrations and other visual design assets.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for writing and
    reviewing Python code.
[^manifest]: [`manifest.json`](../../manifest.json) lists no skill for extracting from, merging,
    filling or editing an existing PDF.
[^status]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) reports designing-pdfs as
    `never`, the status of a skill with no result under `bench/results/<name>/`, and the catalog has
    no `bench/designing-pdfs/` folder of cases.
