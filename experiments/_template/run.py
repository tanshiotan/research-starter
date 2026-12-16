"""1つの条件で実験を行い、結果を JSON に保存する。

これは動作を確かめるための例。乱数の平均を計算するだけなので、experiment() を書き換えて使う。
例: python3 run.py --n 1000 --seed 0
"""
import argparse
import json
import random
import time
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"


def experiment(n: int, seed: int) -> dict:
    rng = random.Random(seed)
    return {"mean": sum(rng.gauss(0, 1) for _ in range(n)) / n}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()

    out = RESULTS / f"n{args.n}_seed{args.seed}.json"
    if out.exists():  # 終わった条件は飛ばす。途中で止まっても続きから回せる
        print(f"skip {out.name}", flush=True)
        return

    start = time.time()
    record = {**vars(args), **experiment(args.n, args.seed)}
    record["seconds"] = round(time.time() - start, 3)

    RESULTS.mkdir(exist_ok=True)
    tmp = out.with_suffix(".tmp")  # 書きかけのファイルを「終わった」と数えないようにする
    tmp.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(out)
    print(f"done {out.name}", flush=True)


if __name__ == "__main__":
    main()
