# Create the project on your Linux PC and publish it to GitHub

## Recommended method using the supplied ZIP file

Download `MITO_RESILIENCE_AI_GitHub_Ready.zip`, then run:

```bash
cd ~/Downloads
unzip MITO_RESILIENCE_AI_GitHub_Ready.zip
mv mito_ai_longevity ~/MITO-RESILIENCE-AI
cd ~/MITO-RESILIENCE-AI
chmod +x setup_project_on_pc.sh
./setup_project_on_pc.sh "$PWD"
```

## Inspect the repository

```bash
find . -maxdepth 3 -type d | sort
git status --short
```

## Create the GitHub repository with GitHub CLI

Install and authenticate the CLI if necessary:

```bash
sudo apt update
sudo apt install gh git unzip -y
gh auth login
```

Create and publish the repository:

```bash
cd ~/MITO-RESILIENCE-AI
git init
git branch -M main
git add .
git commit -m "Initialize MITO RESILIENCE AI bioinformatics project"
gh repo create mtariqi/MITO-RESILIENCE-AI \
  --public \
  --source=. \
  --remote=origin \
  --push \
  --description "Bioinformatics and advanced AI framework for mitochondrial resilience stress metabolic timing and biological aging"
```

If the GitHub repository already exists, connect and push with:

```bash
git remote add origin https://github.com/mtariqi/MITO-RESILIENCE-AI.git
git push -u origin main
```

## Create the software environment

```bash
conda env create -f environment.yml
conda activate mito-resilience-ai
pip install -e .
```

## Run the demonstration workflow

```bash
python -m mitoresilience.simulation --output data/processed/demo_cohort.csv
python -m mitoresilience.modeling \
  --input data/processed/demo_cohort.csv \
  --output results/models/demo_metrics.json
python -m pytest tests -q
```

The demonstration data are synthetic. Do not interpret their model metrics as scientific results.

## Data protection

Never commit identifiable participant data, controlled-access datasets, credentials, API keys, raw sequencing files, model checkpoints containing sensitive information, or data governed by an institutional agreement. Confirm the staged files before every push:

```bash
git status
git diff --cached --stat
```
