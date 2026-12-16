#!/bin/bash
# 条件の組み合わせを並列に流す(macOS / Linux)
#   ./run.sh           同時に4つ流す
#   JOBS=16 ./run.sh   同時に16個流す。共用の計算機では、空きを確かめてから決める
#   PYTHON=~/venvs/research/bin/python ./run.sh   使う Python を変える
set -euo pipefail
cd "$(dirname "$0")"

JOBS="${JOBS:-4}"
PYTHON="${PYTHON:-python3}"
COMMIT="${COMMIT:-$(git rev-parse --short HEAD 2>/dev/null || echo unknown)}"  # 計算サーバーでは手元から渡す

# numpy などが1つの処理で全コアを使い、並列数を超えるのを防ぐ
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1

echo "start $(date '+%Y-%m-%d %H:%M:%S') commit=$COMMIT jobs=$JOBS"

for n in 1000 10000; do
  for seed in 0 1 2; do
    echo "--n $n --seed $seed"
  done
done | xargs -P "$JOBS" -L 1 "$PYTHON" run.py

echo "finish $(date '+%Y-%m-%d %H:%M:%S')"
