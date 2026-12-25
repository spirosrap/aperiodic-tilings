#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH="${PYTHONPATH:-}:$PWD/experiments:$PWD/.work/upstream"
export CHAIR_DIAGONAL_WORK="${CHAIR_HALF_TURN_WORK:-$PWD/.work/halfturn-study}"
mkdir -p "$CHAIR_DIAGONAL_WORK"
python3 experiments/collect_halfturn_survivors.py | tee "$CHAIR_DIAGONAL_WORK/collect.log"
python3 experiments/run_halfturn_diagonal.py | tee "$CHAIR_DIAGONAL_WORK/diagonal.log"
python3 experiments/run_halfturn_cyclic.py | tee "$CHAIR_DIAGONAL_WORK/cyclic.log"
python3 experiments/verify_halfturn.py | tee "$CHAIR_DIAGONAL_WORK/verify.log"
