# MITO-RESILIENCE-AI

An analysis-ready bioinformatics and AI framework for testing whether psychosocial stress, eating timing, sleep, movement, and metabolic state are associated with mitochondrial resilience and biological-aging phenotypes.

## Scientific position

Human hair repigmentation has been documented, but it is rare and the evidence does not establish fasting as a treatment for gray hair. The project therefore treats hair-pigmentation change as an exploratory longitudinal phenotype and focuses its primary inference on measurable mitochondrial, metabolic, inflammatory, and aging biomarkers.

## Primary question

Does improvement in a prespecified mitochondrial-resilience score mediate the association between lower allostatic load or time-restricted eating and slower biological aging over 12 weeks?

## Specific aims

1. Build a reproducible public-data atlas of stress-, fasting-, autophagy-, mitophagy-, and mitochondrial-energy pathways across blood, skeletal muscle, adipose tissue, skin, and hair-follicle cell types.
2. Learn an interpretable multimodal Mitochondrial Resilience Score using pathway activity, clinical biomarkers, wearable time series, and patient-reported outcomes.
3. Test temporal and causal hypotheses in a preregistered longitudinal pilot; evaluate hair-shaft pigmentation only as a secondary exploratory endpoint.
4. identify robust biomarkers that replicate across datasets, assays, demographic strata, and analytic choices.

## Design

| Layer | Inputs | Main methods | Outputs |
|---|---|---|---|
| Public discovery | Bulk and single-cell transcriptomics, proteomics, methylation, clinical metadata | QC, pseudobulk DE, gene-set scoring, meta-analysis | Conserved mitochondrial modules |
| Prospective pilot | Blood RNA, PBMC respiration, metabolomics, inflammatory markers, wearables, surveys | Mixed models, mediation, interrupted time series | Within-person effects and mechanisms |
| Hair substudy | Standardized shaft microscopy and segment-level optical density | Computer vision, change-point detection, blinded QC | Pigmentation transition events |
| AI integration | Molecular, behavioral, clinical, image, and temporal features | Multi-view autoencoder, temporal transformer, sparse supervised model | Resilience score and calibrated predictions |

## Primary and secondary endpoints

- Primary: change in a locked Mitochondrial Resilience Score derived without outcome leakage.
- Key secondary: insulin sensitivity, beta-hydroxybutyrate exposure, inflammatory score, PBMC respiratory reserve, and validated biological-age measures.
- Exploratory: frequency and timing of within-shaft greying or repigmentation transitions.

## Repository structure

```text
mito_ai_longevity/
├── .github/workflows/tests.yml
├── assets/{banners,figures}/
├── configs/project.yaml
├── containers/
├── data/{raw,external,interim,metadata,processed}/
├── docs/analysis_plan.md
├── models/{checkpoints,final}/
├── notebooks/
├── references/
├── reports/{manuscript,supplement}/
├── results/{figures,tables,models,predictions,reports,logs}/
├── scripts/{data_download,preprocessing,analysis,ai,visualization}/
├── src/mitoresilience/
│   ├── features.py
│   ├── simulation.py
│   └── modeling.py
├── tests/test_features.py
├── workflow/Snakefile
├── GITHUB_SETUP.md
├── setup_project_on_pc.sh
├── environment.yml
└── pyproject.toml
```

## Quick start

```bash
conda env create -f environment.yml
conda activate mito-resilience-ai
pip install -e .
python -m mitoresilience.simulation --output data/processed/demo_cohort.csv
python -m mitoresilience.modeling --input data/processed/demo_cohort.csv --output results/models/demo_metrics.json
pytest
```

The demo data are synthetic and are provided only to verify the pipeline.

## Guardrails

- Register one primary estimand and a limited set of secondary estimands before outcome analysis.
- Separate discovery, tuning, and external validation by participant and dataset.
- Fit preprocessing within each training fold; never normalize using the complete cohort.
- Report uncertainty, calibration, missingness, subgroup performance, negative controls, and sensitivity analyses.
- Do not infer clinical benefit from pathway enrichment alone.
- Screen prospective participants for contraindications to fasting; the protocol requires clinical and ethics oversight.

## License and data governance

Code may be released under MIT after institutional review. Controlled human data must remain in approved storage; publish only de-identified derivatives permitted by consent and data-use agreements.
