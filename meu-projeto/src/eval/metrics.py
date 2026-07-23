from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, classification_report

from src.utils.files import load_json, load_pickle, save_json


parser = argparse.ArgumentParser(description="Avalia um modelo treinado.")
parser.add_argument("--test", type=Path, default=Path("data/test.csv"))
parser.add_argument("--model", type=Path, default=Path("models/rf.pkl"))
parser.add_argument("--metadata", type=Path, default=Path("models/rf_metadata.json"))
parser.add_argument("--output", type=Path, default=Path("reports/metrics.json"))
args = parser.parse_args()

test = pd.read_csv(args.test)
model = load_pickle(args.model)
metadata = load_json(args.metadata)

x_test = test[metadata["features"]]
y_test = test["label"]
predictions = model.predict(x_test)

metrics = {
    "model": metadata["name"],
    "test_size": len(test),
    "accuracy": round(accuracy_score(y_test, predictions), 4),
    "classification_report": classification_report(
        y_test,
        predictions,
        output_dict=True,
    ),
}

save_json(metrics, args.output)

print(f"Metricas salvas em {args.output}")
