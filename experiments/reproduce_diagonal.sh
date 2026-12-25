#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH="${PYTHONPATH:-}:$PWD/experiments:$PWD/.work/upstream"
export CHAIR_DIAGONAL_WORK="${CHAIR_DIAGONAL_WORK:-$PWD/.work/diagonal-study}"
mkdir -p "$CHAIR_DIAGONAL_WORK"
python3 experiments/collect_z4_survivors.py | tee "$CHAIR_DIAGONAL_WORK/collect.log"
python3 experiments/diagonal_closure_filter.py J | tee "$CHAIR_DIAGONAL_WORK/inversion-only.log"
python3 experiments/run_diagonal_filter.py | tee "$CHAIR_DIAGONAL_WORK/diagonal-filter.log"
python3 experiments/verify_diagonal_witnesses.py | tee "$CHAIR_DIAGONAL_WORK/verify.log"
