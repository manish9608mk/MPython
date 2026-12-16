#!/usr/bin/env bash
# Local reference, no elevated privileges or service modifications.
set -euo pipefail
work=$(mktemp -d)
trap 'rm -f -- "$work/input.txt" "$work/result.txt"; rmdir -- "$work"' EXIT
umask 077
printf '%s\n' 'books:10' 'food:20' 'books:5' > "$work/input.txt"
# Pipeline: select matching rows then sum the numeric column.
grep '^books:' "$work/input.txt" | awk -F: '{total += $2} END {print total}' > "$work/result.txt"
test "$(cat "$work/result.txt")" = 15
test -r "$work/input.txt"
export MPYTHON_LAB_MODE=local
bash -c 'test "$MPYTHON_LAB_MODE" = local'
printf '%s\n' 'Shell pipeline, environment and file checks passed'
