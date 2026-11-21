# Statistical and machine learning analysis plan

## Estimand

The primary estimand is the mean within-person difference in the locked Mitochondrial Resilience Score from baseline to week 12 between intervention and comparator conditions, adjusted for baseline score and prespecified stratification factors. A randomized design is preferred. If assignment is observational, estimates will be labeled associational and accompanied by propensity-weighting and negative-control analyses.

## Cohort and sampling

A feasibility pilot may begin with 60 to 100 adults, but definitive sample size must be calculated from a prespecified minimally important difference and variance estimated from pilot data. Samples are collected at baseline, week 4, and week 12, with continuous wearable monitoring and weekly surveys. Hair imaging is optional and does not determine eligibility.

## Molecular workflow

RNA sequencing uses sample randomization across extraction and sequencing batches, external RNA controls, blinded identifiers, FastQC and MultiQC, STAR or salmon quantification, gene-level filtering, and DESeq2 or edgeR models. Single-cell analyses use donor-level pseudobulk inference. Pathways are scored with curated MitoCarta, Hallmark, Reactome, KEGG, autophagy, integrated-stress-response, oxidative-phosphorylation, mitochondrial-dynamics, and melanogenesis gene sets.

## AI workflow

The baseline is elastic net with nested group cross-validation. Advanced models include a multi-view variational autoencoder for molecular modalities and a masked temporal transformer for wearable sequences. Late fusion combines out-of-fold predictions. SHAP summaries, pathway-level attributions, counterfactual checks, and feature-stability selection support interpretation. Model selection is based on calibration and external validation, not only discrimination.

## Causal workflow

A directed acyclic graph is locked before analysis. Longitudinal mixed-effects models estimate within-person changes. Targeted maximum likelihood estimation is a sensitivity estimator. Mediation analyses test whether mitochondrial score change links exposure to aging outcomes, using temporal ordering and explicit no-unmeasured-confounding assumptions. Hair transitions are analyzed with Bayesian change-point models and permutation tests.

## Missing data and multiplicity

Reasons for missingness are summarized by group and visit. Multiple imputation is performed inside resampling folds. The primary endpoint uses a two-sided alpha of 0.05. Secondary molecular endpoints use Benjamini-Hochberg false-discovery-rate control. Exploratory hair analyses report posterior intervals and are clearly labeled hypothesis-generating.

## Robustness

Analyses include batch sensitivity, leave-one-dataset-out validation, alternative pathway libraries, negative-control outcomes and exposures, exclusion of medication changes, per-protocol and intention-to-treat estimates, and subgroup performance with uncertainty. No subgroup claim is made when precision or sample size is inadequate.
