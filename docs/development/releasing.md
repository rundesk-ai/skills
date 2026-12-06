---
title: Releasing
subtitle: the version a change gets, the checks before a tag, and how a release is confirmed in Rundesk
intent: |
  Releasing exists so that a tag reaches every project only when the installers accept it, because
  one invalid file makes them reject the whole package.
---

**Releasing** the catalog is the owner's call: nothing reaches a project until a tag exists.

## Versions

The version in `manifest.json` follows semver: a removed or renamed
skill is major, a new skill minor, a change to an existing skill patch. Bump it in the pull request,
merge, then tag `vX.Y.Z` on the merge commit. The installers take the newest tag and ignore untagged
commits, so nothing reaches a project until the tag exists.

## Checks before and after the tag

Tag only a commit the installers accept. One invalid file makes Rundesk reject the whole package, so
every project stops updating at once (v1.3.0 did this with one unquoted `: `):

1. On the merge commit, `./scripts/check.sh` and `./tests/run.sh` pass; `tests/run.sh` parses every
   frontmatter with a real YAML parser.
2. Before tagging, the package installs through Rundesk from that commit: add
   `https://github.com/rundesk-ai/skills/tree/main` as a skill package (Rundesk's
   `skill_package_add`, or Settings), confirm every skill in `manifest.json` is listed, then remove
   that package.
3. After tagging, sync the package (Rundesk's `skill_package_sync` for `rundesk-ai/skills`) and
   confirm it reports the new tag and version with nothing dropped. This is how v1.3.1 was verified.
