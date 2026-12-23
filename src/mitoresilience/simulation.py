# ==============================================================================
# Project     : MITO-RESILIENCE-AI
# File        : src/mitoresilience/simulation.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

"""Generate synthetic longitudinal data for pipeline smoke testing."""

from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def simulate(n: int = 120, seed: int = 20261120) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for pid in range(n):
        arm = rng.integers(0, 2)
        latent = rng.normal()
        for week in (0, 4, 12):
            exposure = arm * week / 12
            stress = 6 - 1.1 * exposure + 0.6 * latent + rng.normal(0, 0.7)
            sleep = 0.78 + 0.04 * exposure - 0.02 * latent + rng.normal(0, 0.03)
            mitophagy = 0.5 * exposure - 0.15 * stress + rng.normal(0, 0.5)
            respiration = 1.0 + 0.45 * exposure + 0.35 * mitophagy + rng.normal(0, 0.5)
            crp = np.exp(0.5 - 0.18 * exposure + 0.08 * stress + rng.normal(0, 0.3))
            rows.append({
                "participant_id": f"P{pid:04d}", "week": week, "arm": arm,
                "perceived_stress": stress, "sleep_efficiency": sleep,
                "mitophagy_pathway": mitophagy,
                "spare_respiratory_capacity": respiration, "crp": crp,
                "age_acceleration": 1.2 * latent - 0.7 * exposure - 0.25 * respiration + rng.normal(),
            })
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--n", type=int, default=120)
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    simulate(args.n).to_csv(output, index=False)


if __name__ == "__main__":
    main()
