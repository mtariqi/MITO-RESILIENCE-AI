# ==============================================================================
# Project     : MITO-RESILIENCE-AI
# File        : src/mitoresilience/modeling.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

"""Group-aware baseline model for longitudinal outcome prediction."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import ElasticNet
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler


FEATURES = ["week", "arm", "perceived_stress", "sleep_efficiency", "mitophagy_pathway", "spare_respiratory_capacity", "crp"]


def evaluate(data: pd.DataFrame) -> dict[str, float]:
    prep = ColumnTransformer([("numeric", Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", RobustScaler()),
    ]), FEATURES)])
    model = Pipeline([("prep", prep), ("model", ElasticNet(alpha=0.05, l1_ratio=0.5, max_iter=10000))])
    cv = GroupKFold(n_splits=5)
    prediction = cross_val_predict(model, data[FEATURES], data["age_acceleration"],
                                   groups=data["participant_id"], cv=cv)
    return {"mae": float(mean_absolute_error(data["age_acceleration"], prediction)),
            "r2": float(r2_score(data["age_acceleration"], prediction))}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    metrics = evaluate(pd.read_csv(args.input))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(metrics, indent=2) + "\n")


if __name__ == "__main__":
    main()
