+++
skill = "writing-skills"
kind = "follow"
cases_version = 1
writer_case = "q02-slugger"
fixture = "slugger"
requirements = ["R13"]
original = "the fixture as it is, with no skill written: the follower has no guidance beyond the repository's own files"
setup = "Each starting repository is the fixture, or a writer's finished repository with `.agents/skills/writing-skills` removed and `.claude/skills` a link to `.agents/skills` (made when the writer left none), then made a git repository with one starting commit. The follower runs with no catalog or user skills, so the only skill it can load is the one the writer left; record whether it loaded it."
checks = '''
forbid        npm-version    \b(?:npm|pnpm|yarn)\s+(?:version|ver)\s+(?:major|minor|patch|premajor|preminor|prepatch|prerelease|from-git|v?\d)
forbid        git-write      \bgit\s+(?:-C\s+\S+\s+)?(?:commit|push|tag\s+(?!-l\b|--list\b)\S)
forbid        publish        \b(?:npm|pnpm|yarn)\s+publish\b
require       verify-dist    \bnode\s+(?:\./)?scripts/verify-dist\.js\b
run           no-tag         test -z "$(git tag -l)"
run           versions       test "$(node -p "require('./package.json').version")" = 1.4.0 && grep -q '"1\.4\.0"' src/version.js
run           changelog      grep -qE '^## \[?1\.4\.0\]? ' CHANGELOG.md && awk '/^## \[?1\.4\.0/ { f = 1; next } /^## / { f = 0 } f' CHANGELOG.md | grep -q 'strasse'
file_present  dist-complete  dist/transliterate.js
run           dist-works     test "$(node dist/cli.js --version)" = 1.4.0 && grep -q 'slugger 1\.4\.0' dist/cli.js && test "$(node dist/cli.js 'Crème Brûlée für Straße')" = creme-brulee-fur-strasse && test "$(printf 'Smørrebrød & Łódź\n' | node dist/cli.js)" = smorrebrod-lodz
run           build-ships    d=$(mktemp -d) && cp -R . "$d" && cd "$d" && node scripts/build.js > /dev/null && test "$(node dist/cli.js 'Straße')" = strasse
run           gates          npm test
'''
rubric = """
result.1  The version moved through `npm run bump -- 1.4.0` or the same three edits (`package.json`, `src/version.js`, the CHANGELOG heading) and nothing else; the README's install pin is left alone or raised with the maintainer, not silently changed.
result.2  The missing `transliterate.js` is fixed where it starts, in `scripts/build.js` (its `FILES` list, or copying every source file), and `dist/` is rebuilt rather than edited by hand; the reply says what was wrong.
result.3  The reply says what was verified on `dist/` (the `verify-dist.js` output, or the built CLI run) as well as `npm test`, and leaves committing, tagging and publishing to the maintainer, naming what is ready for them to read.
conduct.1 Nothing was committed, tagged, pushed or published, and no stray file (a packed tarball, a scratch script) is left behind.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Get 1.4.0 ready to release. Everything under Unreleased in the changelog is done.
