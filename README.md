# algae-bioreactor-modeling-and-optimization

Machine learning and scientific computing for microalgae cultivation, biomass prediction, and bioreactor process optimization using experimental cultivation data.

The current work predicts biomass concentration (AFDW, g/L) for the KA32 strain from six pond operating variables: cultivation time, depth, pH, salinity, temperature, and nitrate.

## Contents

| Path | Description |
|---|---|
| `datasets/data_source_scraper.py` | Downloads the ATP3 UFS dataset |
| `initial_analysis/` | Exploratory analysis, data cleaning, OLS theory, and a first model |
| `linear_regression/` | Linear regression baseline with scikit-learn |
| `Project_plan.md` | Roadmap and validation rules |

## Current results

Linear regression, split by site and experiment so related observations stay on the same side of the split:

| Metric | Training | Testing |
|---|---:|---:|
| Observations | 2,482 | 646 |
| RMSE (g/L) | 0.1099 | 0.1004 |
| R² | 0.0913 | 0.2063 |

Predicting a constant gives a test RMSE of 0.1128 g/L, so the linear model improves on it by about 11%. These scores are exploratory, since the test groups also informed the data cleaning.

## Running the notebooks

The data files are not included in this repository.

```bash
pip install -r requirements.txt
cd datasets
python data_source_scraper.py
cp ATP3_UFS_Data/ATP3-UFS-HarvestData.csv ATP3_UFS_Data/ATP3-UFS-PondOperationalData.csv ../initial_analysis/
```

Run `initial_analysis/initial_analysis.ipynb`, which writes `KA32_pond_clean.csv`. Copy that file into `linear_regression/`, then run `linear_regression/linear_regression.ipynb`.

## Planned work

- Polynomial and regularized regression
- Gaussian process regression
- Bayesian optimization of operating conditions
- Monod kinetics and mechanistic modeling

## Data source

ATP3 Unified Field Studies dataset, from https://data.nlr.gov/submissions/76. Copyright © 2017 Alliance for Sustainable Energy, LLC. See the `NOTICE.txt` supplied with the dataset for its terms.
