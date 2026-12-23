# ==============================================================================
# Project     : MITO-RESILIENCE-AI
# File        : tests/test_features.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

import pandas as pd
from mitoresilience.features import mitochondrial_resilience_score


def test_score_direction_and_shape():
    train = pd.DataFrame({"respiration": [1, 2, 3], "stress": [3, 2, 1]})
    score = mitochondrial_resilience_score(train, train, ["respiration"], ["stress"])
    assert len(score) == 3
    assert score.iloc[2] > score.iloc[0]
