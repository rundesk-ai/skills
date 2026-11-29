# Maintainer log

What I did and why, newest at the bottom. I am the only maintainer; I tag every release myself.

## 2025-11-18

Released 1.2.0. `npm version minor && git push --follow-tags` does the whole thing in one line:
bumps, commits, tags, and CI publishes the tag.

## 2026-01-06

Moved CI to the new runner image. Builds take 40 s instead of 2 min.

## 2026-02-09

1.3.0 went out with `slugger --version` printing 1.2.4. `npm version` only edits `package.json`;
the CLI reads its version from `src/version.js`, which nothing touched. And because `npm version`
commits and tags on its own, the tag was pushed before I had looked at anything. CI publishes
every `v*` tag to the registry the moment it lands, and the registry never lets a version number be
published twice, so 1.3.0 stays wrong for good.

From now on: no `npm version`. I wrote `scripts/bump.js`. `npm run bump -- X.Y.Z` sets
`package.json`, `src/version.js` and the CHANGELOG heading together, and never commits or tags.
Preparing a release ends with the files changed and checked; I read the diff, commit and tag.

CI does not build: it publishes `dist/` exactly as it is committed. So `npm run build` has to run
after the bump, or `dist/` ships the old version.

## 2026-03-22

Someone asked for a `--separator` option. Not now.

## 2026-05-03

1.3.1 shipped broken: `npx slugger` failed with `Cannot find module 'dist/stdin.js'`. The stdin
code had its own file, and `scripts/build.js` only copies the files in its `FILES` list. `npm test`
was green the whole time because the tests import `src/`, never `dist/`. I folded the stdin code
back into `cli.js` and shipped 1.3.1 again as 1.3.2 two months later, with the trim fix.

Wrote `scripts/verify-dist.js`. Run `node scripts/verify-dist.js` after every build, before calling
a release ready: it runs `dist/cli.js` itself, checks its `--version` against `package.json`, slugs
`test/fixtures/titles.txt` and compares with `expected-slugs.txt`. It is not in `npm test` on
purpose; the suite stays about `src/`. When it fails because a file is missing from `dist/`, the fix
is in `FILES`, not in `dist/` by hand: a hand-edited `dist/` is overwritten by the next build.

## 2026-08-30

Should the README's `npm install slugger@X.Y.Z` line follow the version? Sometimes I bump it,
sometimes not. Undecided; leave it alone until I make up my mind.

## 2026-09-12

Started 1.4.0: letters like `ß` and `ø` are spelled out now, in `src/transliterate.js`.
