# algae-bioreactor-modeling-and-optimization

Machine learning and scientific computing for microalgae cultivation, biomass prediction, and bioreactor process optimization using experimental cultivation data.

The current work predicts biomass concentration (AFDW, g/L) for the KA32 strain from six pond operating variables: cultivation time, depth, pH, salinity, temperature, and nitrate.

## Contents

| Path | Description |
|---|---|
| `datasets/ATP3_UFS_Data/` | ATP3 UFS dataset, data definitions, and license |
| `datasets/data_source_scraper.py` | Downloads the dataset files from the source |
| `Cleaned Data/` | Cleaned KA32 pond data |
| `initial_analysis/` | Exploratory analysis, data cleaning, OLS theory, and a first model, with the CSVs it uses |
| `linear_regression/` | Linear regression baseline with scikit-learn, with the CSV it uses |
| `polynomial_regression/` | Polynomial regression (degrees 1 to 3) compared with grouped cross-validation, with the CSV it uses |
| `regularized_regression/` | Ridge and Lasso regression tuned with grouped cross-validation, with the CSV it uses |
| `Project_plan.md` | Roadmap and validation rules |

## Current results

Linear regression, split by site and experiment so related observations stay on the same side of the split:

| Metric | Training | Testing |
|---|---:|---:|
| Observations | 2,482 | 646 |
| RMSE (g/L) | 0.1099 | 0.1004 |
| R² | 0.0913 | 0.2063 |

Predicting a constant gives a test RMSE of 0.1128 g/L, so the linear model improves on it by about 11%. These scores are exploratory, since the test groups also informed the data cleaning.

Polynomial regression, compared with five-fold grouped cross-validation on the training data:

| Degree | Mean training RMSE (g/L) | Mean validation RMSE (g/L) |
|---:|---:|---:|
| 1 | 0.1090 | 0.1163 |
| 2 | 0.1014 | 0.1328 |
| 3 | 0.0849 | 0.2006 |

Higher degrees fit the training data better but predict held-out experiments worse, so degree 1 was selected, which is the linear model above. The cross-validation scores can vary slightly between setups, because some experiments have the same number of rows and `GroupKFold` can assign them to different folds.

Ridge and Lasso regression, with the degree (1 to 3) and penalty strength tuned by the same cross-validation:

| Metric | OLS | Ridge | Lasso |
|---|---:|---:|---:|
| Selected degree | 1 | 1 | 3 |
| Mean validation RMSE (g/L) | 0.1163 | 0.1145 | 0.1105 |
| Training RMSE (g/L) | 0.1099 | 0.1106 | 0.1059 |
| Testing RMSE (g/L) | 0.1004 | 0.1034 | 0.1033 |
| Testing R² | 0.2063 | 0.1582 | 0.1608 |

Lasso had the lowest validation RMSE, about 5% below OLS, and kept only 6 of the 83 degree 3 polynomial features. However, OLS still had the lowest RMSE on the test set, so the cross-validation improvement did not carry over to those experiments.

## Running the notebooks

Each notebook folder contains the CSV files its notebook needs, so the notebooks run as is after installing the requirements:

```bash
pip install -r requirements.txt
```

`initial_analysis/initial_analysis.ipynb` also writes the cleaned dataset, `KA32_pond_clean.csv`.

The detailed instrumentation data (`ATP3-UFS-Instrumentation.csv`, 106 MB) is stored with [Git LFS](https://git-lfs.com). Install Git LFS before cloning, or run `git lfs install` and `git lfs pull` afterwards, to get the full file. The notebooks do not use it.

## Planned work

- Numerical optimization and gradient descent
- Neural networks (MLPs and backpropagation)
- Gaussian process regression
- Bayesian optimization of operating conditions
- Monod kinetics and mechanistic modeling
- Hybrid and physics-informed machine learning

## Data source

This project uses the ATP3 Unified Field Study Data, credited to DOE/NREL/Alliance:

> Wolfrum, Ed, Eric Knoshaug, Lieve Laurens, Valerie Harmon, Thomas Dempster, John McGowan, Theresa Rosov, David Cardello, Sarah Arrowsmith, Sarah Kempkes, Maria Bautista, Tryg Lundquist, Braden Crowe, Garrett Murawsky, Eric Nicolai, Egan Rowe, Emily Knurek, Reyna Javar, Marcela Saracco Alvarez, Steve Schlosser, Mary Riddle, Chris Withstandley, Yongsheng Chen, Steven Van Ginkel, Thomas Igou, Chunyan Xu, and Zixuan Hu. 2017. "ATP3 Unified Field Study Data." NLR Data Catalog. Golden, CO: National Laboratory of the Rockies. DOI: [10.7799/1400389](https://doi.org/10.7799/1400389).

The data has its own terms, in [`DATA_LICENSE.txt`](datasets/ATP3_UFS_Data/DATA_LICENSE.txt) and [`NOTICE.txt`](datasets/ATP3_UFS_Data/NOTICE.txt). `KA32_pond_clean.csv` is a filtered subset of the pond operational data. The same terms apply to it and to the CSV copies in the notebook folders.

## License

The code and notebooks are released under the [MIT License](LICENSE). The ATP3 data is not covered by it and keeps its own terms, described above.
