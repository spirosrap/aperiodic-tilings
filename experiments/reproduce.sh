#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${1:-$ROOT/.work}"
mkdir -p "$WORK"
WORK="$(cd "$WORK" && pwd)"
REV=b174f72a00bf542e06274ce81aa9041e99b3e23f
if [[ ! -d "$WORK/upstream/.git" ]]; then
  git clone https://github.com/dimkadimon/Monotile-RN.git "$WORK/upstream"
fi
git -C "$WORK/upstream" checkout --detach "$REV"
cd "$WORK/upstream"
python3 cert6.py 3 trivial N3run "{'0':(0,1,2),(0,0,0):(0,1,2),(0,0,1):(0,2,1),(0,1,0):(2,1,0),(0,1,1):(1,2,0),(1,0,0):(1,0,2),(1,0,1):(0,1,2),(1,1,0):(2,0,1)}" noprop | tee "$WORK/3d-run.log"
grep -q 'CERTIFIED=True' "$WORK/3d-run.log"
python3 cert6.py 4 trivial N4run | tee "$WORK/4d-run.log"
grep -q 'closure: offset(39972)' "$WORK/4d-run.log"
cd "$WORK"
PYTHONPATH="$WORK/upstream" python3 "$ROOT/experiments/witness.py" | tee "$WORK/witness.log"
