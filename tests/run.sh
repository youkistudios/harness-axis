#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP=$(mktemp -d "${TMPDIR:-/tmp}/harness-axis-tests.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cd "$ROOT"
PYTHONPATH=src python3 -m unittest discover -s tests -v
CLAUDE_CONFIG_DIR="$TMP/claude" AGENTS_CONFIG_DIR="$TMP/codex" HARNESS_AXIS_PREFIX="$TMP/prefix" ./install.sh >/dev/null
"$TMP/prefix/bin/harness" review fixtures/synthetic-small --output "$TMP/run" >/dev/null
"$TMP/prefix/bin/harness" verify "$TMP/run" >/dev/null
"$TMP/prefix/bin/harness" atlas "$TMP/run" --target fixtures/synthetic-small --output "$TMP/atlas.html" >/dev/null
"$TMP/prefix/bin/harness" forge-plan "$TMP/run" --target fixtures/synthetic-small --change fixtures/synthetic-small/change.json --output "$TMP/plan" >/dev/null
[ -f "$TMP/run/HARNESS-AXIS.html" ] && [ -f "$TMP/plan/APPROVALS.json" ]
for root in "$TMP/claude" "$TMP/codex"; do
  for skill in harness-score harness-atlas harness-forge; do [ -f "$root/skills/$skill/SKILL.md" ]; done
  [ -f "$root/harness-axis.manifest" ]
done
printf '\nlocal edit\n' >> "$TMP/claude/skills/harness-score/SKILL.md"
if CLAUDE_CONFIG_DIR="$TMP/claude" AGENTS_CONFIG_DIR="$TMP/codex" HARNESS_AXIS_PREFIX="$TMP/prefix" ./install.sh >/dev/null 2>&1; then
  echo "installer overwrote a modified managed skill" >&2; exit 1
fi
mkdir -p "$TMP/symlink-client" "$TMP/real-skills"; ln -s "$TMP/real-skills" "$TMP/symlink-client/skills"
if CLAUDE_CONFIG_DIR="$TMP/symlink-client" HARNESS_AXIS_CLIENTS=claude HARNESS_AXIS_SKIP_PACKAGE=1 ./install.sh >/dev/null 2>&1; then
  echo "installer traversed a symlinked skills parent" >&2; exit 1
fi
mkdir -p "$TMP/symlink-prefix" "$TMP/real-lib"; ln -s "$TMP/real-lib" "$TMP/symlink-prefix/lib"
if HARNESS_AXIS_PREFIX="$TMP/symlink-prefix" HARNESS_AXIS_CLIENTS=codex AGENTS_CONFIG_DIR="$TMP/other-codex" ./install.sh >/dev/null 2>&1; then
  echo "installer traversed a symlinked lib parent" >&2; exit 1
fi
python3 scripts/build_dist.py --check
python3 scripts/validate_repo.py
printf 'Harness Axis live-skill suite: PASS\n'
