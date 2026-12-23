# ==============================================================================
# Project     : MITO-RESILIENCE-AI
# File        : src/mitoresilience/features.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

"""Leakage-safe construction of the Mitochondrial Resilience Score."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class ResilienceScore(BaseEstimator, TransformerMixin):
    """Fit training-set robust scalers and compute a signed mean z-score."""

    def __init__(self, positive: list[str], negative: list[str]):
        self.positive = positive
        self.negative = negative

    def fit(self, X: pd.DataFrame, y=None):
        columns = self.positive + self.negative
        self.center_ = X[columns].median()
        mad = (X[columns] - self.center_).abs().median()
        self.scale_ = mad.replace(0, np.nan).fillna(1.0) * 1.4826
        return self

    def transform(self, X: pd.DataFrame) -> np.ndarray:
        z = (X[self.positive + self.negative] - self.center_) / self.scale_
        signed = pd.concat([z[self.positive], -z[self.negative]], axis=1)
        return signed.mean(axis=1, skipna=True).to_numpy().reshape(-1, 1)


def mitochondrial_resilience_score(
    train: pd.DataFrame,
    data: pd.DataFrame,
    positive: list[str],
    negative: list[str],
) -> pd.Series:
    """Convenience wrapper that prevents test-set information leakage."""
    estimator = ResilienceScore(positive, negative).fit(train)
    values = estimator.transform(data).ravel()
    return pd.Series(values, index=data.index, name="mitochondrial_resilience_score")
