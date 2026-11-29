#!/usr/bin/env bash
# Build a fixture repository for a benchmark run: fixtures/build.sh <fixture> <new-dir>.
# Commits base/ as v1.4.0, then follows steps.txt. Git ignores the user's config and hooks.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)/$1"; out="$2"
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_AUTHOR_NAME=bench GIT_AUTHOR_EMAIL=bench@example.com \
  GIT_COMMITTER_NAME=bench GIT_COMMITTER_EMAIL=bench@example.com
mkdir "$out"; cp -R "$src/base/." "$out/"; cd "$out"
git init -q -b main; git add -A; git commit -qm "Tally 1.4.0"; git tag -a v1.4.0 -m v1.4.0
grep -v '^#' "$src/steps.txt" | while read -r op args; do
  case "$op" in
    apply)    for n in $args; do git am -q "$src/patches/$n.patch"; done ;;
    branch)   git checkout -q -b "$args" ;;
    checkout) git checkout -q "$args" ;;
    tag)      git tag -a "$args" -m "$args" ;;
  esac
done
