from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from src.utils.files import save_json, save_pickle


parser = argparse.ArgumentParser(description="Treina um RandomForestClassifier.")
parser.add_argument("--train", type=Path, default=Path("data/train.csv"))
parser.add_argument("--model-output", type=Path, default=Path("models/rf.pkl"))
parser.add_argument("--metadata-output", type=Path, default=Path("models/rf_metadata.json"))
parser.add_argument("--n-estimators", type=int, default=100)
parser.add_argument("--max-depth", type=int, default=4)
parser.add_argument("--seed", type=int, default=42)
args = parser.parse_args()

train = pd.read_csv(args.train)
features = ["x1", "x2"]
x_train = train[features]
y_train = train["label"]

model = RandomForestClassifier(
    n_estimators=args.n_estimators,
    max_depth=args.max_depth,
    random_state=args.seed,
)
model.fit(x_train, y_train)

predictions = model.predict(x_train)
metadata = {
    "name": "random-forest-demo",
    "kind": "RandomForestClassifier",
    "features": features,
    "train_accuracy": round(accuracy_score(y_train, predictions), 4),
}

save_pickle(model, args.model_output)
save_json(metadata, args.metadata_output)

print(f"Modelo salvo em {args.model_output}")
print(f"Metadados salvos em {args.metadata_output}")
