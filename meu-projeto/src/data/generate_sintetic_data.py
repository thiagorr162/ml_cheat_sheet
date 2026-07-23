from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

from src.utils.files import ensure_parent_dir


parser = argparse.ArgumentParser(description="Gera dados sinteticos para classificacao.")
parser.add_argument("--output", type=Path, default=Path("data/raw.csv"))
parser.add_argument("--n-rows", type=int, default=200)
parser.add_argument("--seed", type=int, default=42)
args = parser.parse_args()

random.seed(args.seed)
ensure_parent_dir(args.output)

rows = []
for _ in range(args.n_rows):
    x1 = random.random()
    x2 = random.random()
    noise = random.uniform(-0.15, 0.15)
    label = int(x1 + x2 + noise > 1.0)
    rows.append({"x1": round(x1, 4), "x2": round(x2, 4), "label": label})

with args.output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["x1", "x2", "label"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Dados sinteticos salvos em {args.output}")
