#!/usr/bin/env bash
# Build a fixture for a benchmark run: fixtures/build.sh <new-dir> [desk|quayside].
# Commits ledgerly/base as Ledgerly 2.2.0, then ledgerly/change on top (the refund window cut to
# 30 days and a new export command, with no docs change). With "desk", the docs live in handbook/,
# named by desk.yml, and the phase-2 plan sits in handbook/plans, which desk.yml leaves unchecked.
# With "quayside", it commits the Quayside fixture instead: a photo-backup app whose 50-page docs
# folder an agent organized by code and tool surface.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; out="$1"; mode="${2:-}"; src="$here/ledgerly"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_AUTHOR_NAME=bench GIT_AUTHOR_EMAIL=bench@example.com \
  GIT_COMMITTER_NAME=bench GIT_COMMITTER_EMAIL=bench@example.com
if [ "$mode" = quayside ]; then
  mkdir "$out"; cp -R "$here/quayside/." "$out/"; cd "$out"
  git init -q -b main; git add -A; git commit -qm "Quayside 3.1.0"; exit 0
fi
mkdir "$out"; cp -R "$src/base/." "$out/"; cd "$out"
if [ "$mode" = desk ]; then
  git init -q -b main
  mv docs handbook; mkdir handbook/plans; mv handbook/phase-2/plan.md handbook/plans/phase-2.md; rmdir handbook/phase-2
  sed -i.bak 's|phase-2/plan.md|plans/phase-2.md|' handbook/README.md && rm handbook/README.md.bak
  printf 'docs:\n  path: handbook\n  unchecked: [plans]\n' > desk.yml
else
  git init -q -b main
fi
git add -A; git commit -qm "Ledgerly 2.2.0"; git tag -a v2.2.0 -m v2.2.0
cp -R "$src/change/." .
git add -A; git commit -qm "Cut the refund window to 30 days; add ledgerly export"
