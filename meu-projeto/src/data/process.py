from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.utils.files import ensure_parent_dir


parser = argparse.ArgumentParser(description="Separa dados em treino e teste.")
parser.add_argument("--input", type=Path, default=Path("data/raw.csv"))
parser.add_argument("--train-output", type=Path, default=Path("data/train.csv"))
parser.add_argument("--test-output", type=Path, default=Path("data/test.csv"))
parser.add_argument("--test-size", type=float, default=0.2)
parser.add_argument("--seed", type=int, default=42)
args = parser.parse_args()

data = pd.read_csv(args.input)

train, test = train_test_split(
    data,
    test_size=args.test_size,
    random_state=args.seed,
    stratify=data["label"],
)

ensure_parent_dir(args.train_output)
ensure_parent_dir(args.test_output)
train.to_csv(args.train_output, index=False)
test.to_csv(args.test_output, index=False)

print(f"Treino salvo em {args.train_output}")
print(f"Teste salvo em {args.test_output}")
