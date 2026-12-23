#!/usr/bin/env bash
# ==============================================================================
# Project     : MITO-RESILIENCE-AI
# File        : setup_project_on_pc.sh
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

set -euo pipefail

PROJECT_DIR="${1:-$PWD/MITO-RESILIENCE-AI}"

mkdir -p "$PROJECT_DIR"/{assets/{banners,figures},configs,containers,data/{external,interim,metadata,processed,raw/{controlled,public}},docs,models/{checkpoints,final},notebooks,references,reports/{manuscript,supplement},results/{figures,logs,models,predictions,reports,tables},scripts/{ai,analysis,data_download,preprocessing,visualization},src/mitoresilience,tests,workflow/envs,.github/workflows}

for directory in \
  assets/banners assets/figures containers data/external data/interim data/metadata \
  data/raw/controlled data/raw/public models/checkpoints models/final notebooks references \
  reports/manuscript reports/supplement results/figures results/logs results/predictions \
  results/reports results/tables scripts/ai scripts/analysis scripts/data_download \
  scripts/preprocessing scripts/visualization workflow/envs; do
  : > "$PROJECT_DIR/$directory/.gitkeep"
done

printf 'Project folders created at: %s\n' "$PROJECT_DIR"
printf 'Next: copy the repository files into this directory, then follow GITHUB_SETUP.md.\n'
