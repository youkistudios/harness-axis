#!/bin/sh
set -eu
REPO=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
CLIENTS=${HARNESS_AXIS_CLIENTS:-claude,codex}
CLAUDE_ROOT=${CLAUDE_CONFIG_DIR:-"$HOME/.claude"}
CODEX_ROOT=${AGENTS_CONFIG_DIR:-"$HOME/.agents"}
PREFIX=${HARNESS_AXIS_PREFIX:-"$HOME/.local"}
VERSION=$(cat "$REPO/VERSION")

hash_file() { if command -v shasum >/dev/null 2>&1; then shasum -a 256 "$1" | awk '{print $1}'; else sha256sum "$1" | awk '{print $1}'; fi; }
contains() { case ",$CLIENTS," in *",$1,"*) return 0;; *) return 1;; esac; }
real_dir() { [ ! -L "$1" ] && { [ ! -e "$1" ] || [ -d "$1" ]; }; }
safe_parents() {
  python3 - "$1" "$2" <<'PY'
import pathlib,sys
root=pathlib.Path(sys.argv[1]); rel=pathlib.PurePosixPath(sys.argv[2]); cur=root
if cur.is_symlink(): raise SystemExit(1)
for part in rel.parts[:-1]:
    cur=cur/part
    if cur.is_symlink(): raise SystemExit(1)
PY
}

install_root() {
  root=$1; manifest="$root/harness-axis.manifest"
  real_dir "$root" || { echo "refusing unsafe client root: $root" >&2; return 1; }
  safe_parents "$root" "skills/harness-score/SKILL.md" || { echo "refusing symlinked skills path: $root/skills" >&2; return 1; }
  mkdir -p "$root/skills"
  [ ! -L "$manifest" ] && { [ ! -e "$manifest" ] || [ -f "$manifest" ]; } || { echo "refusing unsafe manifest: $manifest" >&2; return 1; }
  tmp=$(mktemp "${TMPDIR:-/tmp}/harness-axis-manifest.XXXXXX")
  for skill in harness-score harness-atlas harness-forge; do
    src="$REPO/skills/$skill/SKILL.md"; rel="skills/$skill/SKILL.md"; dst="$root/$rel"
    safe_parents "$root" "$rel" || { echo "refusing symlinked target path: $dst" >&2; rm -f "$tmp"; return 1; }
    [ ! -L "$dst" ] && { [ ! -e "$dst" ] || [ -f "$dst" ]; } || { echo "refusing non-regular target: $dst" >&2; rm -f "$tmp"; return 1; }
    prior=""; [ -f "$manifest" ] && prior=$(awk -F '\t' -v p="$rel" '$2==p{print $1}' "$manifest")
    if [ -f "$dst" ]; then
      current=$(hash_file "$dst")
      if [ -n "$prior" ] && [ "$current" != "$prior" ]; then echo "refusing modified managed file: $dst" >&2; rm -f "$tmp"; return 1; fi
      if [ -z "$prior" ] && ! cmp -s "$src" "$dst"; then echo "refusing unrelated file: $dst" >&2; rm -f "$tmp"; return 1; fi
    fi
    mkdir -p "$(dirname "$dst")"; cp "$src" "$dst"
    printf '%s\t%s\n' "$(hash_file "$dst")" "$rel" >> "$tmp"
  done
  mv "$tmp" "$manifest"; chmod 600 "$manifest"
  echo "installed skills -> $root"
}

install_cli() {
  real_dir "$PREFIX" || { echo "refusing unsafe prefix: $PREFIX" >&2; exit 1; }
  safe_parents "$PREFIX" "bin/harness" || { echo "refusing symlinked prefix/bin" >&2; exit 1; }
  safe_parents "$PREFIX" "lib/harness-axis/$VERSION" || { echo "refusing symlinked prefix/lib path" >&2; exit 1; }
  base="$PREFIX/lib/harness-axis"; package="$base/$VERSION"; launcher="$PREFIX/bin/harness"; launcher_hash="$base/launcher.sha256"
  mkdir -p "$base" "$PREFIX/bin"
  [ ! -L "$base" ] && [ ! -L "$PREFIX/lib" ] && [ ! -L "$PREFIX/bin" ] || { echo "refusing symlinked install parents" >&2; exit 1; }
  [ ! -L "$launcher_hash" ] && { [ ! -e "$launcher_hash" ] || [ -f "$launcher_hash" ]; } || { echo "refusing unsafe launcher ownership file: $launcher_hash" >&2; exit 1; }
  package_exists=0
  if [ -e "$package" ] || [ -L "$package" ]; then
    [ -d "$package" ] && [ ! -L "$package" ] && [ -f "$package/.harness-axis-owned" ] && [ ! -L "$package/.harness-axis-owned" ] && grep -qx "$VERSION" "$package/.harness-axis-owned" || { echo "refusing unowned package path: $package" >&2; exit 1; }
    diff -qr "$package/harness_axis" "$REPO/src/harness_axis" >/dev/null || { echo "refusing to replace changed package at the same version: $package" >&2; exit 1; }
    package_exists=1
  fi
  if [ -e "$launcher" ] || [ -L "$launcher" ]; then
    [ -f "$launcher" ] && [ ! -L "$launcher" ] && [ -f "$launcher_hash" ] && [ "$(hash_file "$launcher")" = "$(cat "$launcher_hash")" ] || { echo "refusing unowned or modified launcher: $launcher" >&2; exit 1; }
  fi
  if [ "$package_exists" = 0 ]; then
    stage=$(mktemp -d "$base/.package.XXXXXX")
    cp -R "$REPO/src/harness_axis" "$stage/harness_axis"
    printf '%s\n' "$VERSION" > "$stage/.harness-axis-owned"
    mv "$stage" "$package"
  fi
  launcher_tmp=$(mktemp "$PREFIX/bin/.harness.XXXXXX")
  cat > "$launcher_tmp" <<EOF
#!/bin/sh
PYTHONPATH="$package\${PYTHONPATH:+:\$PYTHONPATH}" exec python3 -m harness_axis "\$@"
EOF
  chmod +x "$launcher_tmp"; mv "$launcher_tmp" "$launcher"
  hash_file "$launcher" > "$launcher_hash"; chmod 600 "$launcher_hash"
  echo "installed CLI -> $launcher"
}

case "$CLIENTS" in claude|codex|claude,codex|codex,claude) ;; *) echo "HARNESS_AXIS_CLIENTS must be claude, codex, or both" >&2; exit 2;; esac
[ "${HARNESS_AXIS_SKIP_PACKAGE:-0}" = 1 ] || install_cli
contains claude && install_root "$CLAUDE_ROOT"
contains codex && install_root "$CODEX_ROOT"
echo "Harness Axis installed. Run: harness review TARGET --output RUN_DIR"
