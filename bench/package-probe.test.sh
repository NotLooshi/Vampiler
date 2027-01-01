#!/bin/sh
# Requires the four real tools first. Run in an isolated Linux environment.
set -eu
probe="$(dirname "$0")/package-probe.cjs"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
node "$probe" > "$work/report.json"
node -e '
  const rows = require(process.argv[1])
  require("node:assert/strict").deepEqual(
    rows.map(x => [x.root, x.nested, x.gushMatchesNpm, x.tsc, x.tsb]),
    [["a","a",true,0,0],["b","a",true,2322,2322],["a","a",true,0,0]])
' "$work/report.json"

reject() {
  if PATH="$work:$PATH" node "$probe" > "$work/out" 2> "$work/err"; then
    echo "Unexpected success for $1" >&2
    exit 1
  fi
  test ! -s "$work/out"
  grep -Fx "Probe inconclusive. $1" "$work/err"
}

printf '%s\n' '#!/bin/sh' 'exit 127' > "$work/gush"
chmod +x "$work/gush"
reject 'gush failed or returned unexpected diagnostics'
printf '%s\n' '#!/bin/sh' 'echo "[]"' > "$work/gush"
reject 'placement mismatch'
rm "$work/gush"
printf '%s\n' '#!/bin/sh' 'exit 0' > "$work/tsb"
chmod +x "$work/tsb"
reject 'tsb failed or returned unexpected diagnostics'
cat "$work/report.json"
