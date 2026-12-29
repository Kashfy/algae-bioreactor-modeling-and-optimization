# Algae Cultivation and Bioreactor — Machine Learning Roadmap

## Objective

Develop an understanding of machine learning from both a mathematical and an implementation perspective, using the ATP3 UFS algae cultivation dataset. The eventual research goal is to use Gaussian process regression (GPR) and Bayesian optimization (BO) to investigate cultivation conditions, and to develop the skills needed to implement and extend algorithms from scratch.

## Completed Work

- [x] Exploratory data analysis and selection of the KA32 strain.
- [x] Initial cleaning: missing targets, inoculum samples, and negative biomass measurements.
- [x] Export of the cleaned pond dataset (4,580 observations, 30 original columns).
- [x] Selection of six operating features and AFDW.g.L as the target.
- [x] Missing-feature filtering, retaining observations with at most one missing input.
- [x] Grouped splitting by SiteID and ExperimentID to separate experimental runs.
- [x] Training-only standardization and KNN imputation (five neighbors as a starting choice).
- [x] Preliminary OLS theory and a small NumPy implementation of the normal equations.
- [x] Independent reconstruction of the linear regression notebook using Scikit-learn.
- [x] Evaluation against a constant baseline, parity plots, residual analysis, and outlier investigation.

### Current linear regression baseline

| Metric | Training | Testing |
|---|---:|---:|
| Observations | 2,482 | 646 |
| RMSE (g/L) | 0.1099 | 0.1004 |
| R² | 0.0913 | 0.2063 |

Constant baseline test RMSE: 0.112839 g/L. The revised linear model reduced RMSE by approximately 10.99% relative to that baseline. The largest squared residual accounted for 1.94% of test SSE, compared with 14.48% in the preliminary model. The test sets differ slightly, so the two models' metrics do not prove improved generalization.

The current notebook is complete as an exploratory linear regression baseline. The full OLS derivation and numerical solvers remain topics to revisit.

## Learning Workflow

For each new model:

1. Understand the intuition, assumptions, and purpose of the algorithm.
2. Derive the key equations at an appropriate mathematical level.
3. Implement the core method from scratch with NumPy on a small example when practical.
4. Compare with a library implementation.
5. Apply the method to the algae dataset.
6. Evaluate, diagnose, and interpret the model from a chemical engineering perspective.
7. Document conclusions, limitations, and decisions in Markdown cells.

## Polynomial Regression

Notebook: `polynomial_regression/polynomial_regression.ipynb`.

- [x] Understand why a polynomial can be nonlinear in the input but linear in its coefficients.
- [x] Revisit the OLS objective, vector norms, design matrix, gradient, and normal equations.
- [x] Construct polynomial features manually using NumPy (done in a separate notebook outside this project).
- [x] Fit a small polynomial example using least squares and compare with Scikit-learn's PolynomialFeatures and LinearRegression (same separate notebook).
- [x] Establish a grouped validation procedure on the training data; fit preprocessing separately within each fold.
- [x] Compare the linear model with polynomial degrees 2 and 3 using the same validation groups.
- [x] Evaluate performance, identify overfitting, and interpret limitations.
- [x] Revisit underfitting and the bias-variance tradeoff (covered in the regularized regression notebook).

Still open:

- [ ] Inspect residuals.

**Key question:** Can nonlinear feature transformations capture relationships between cultivation conditions and biomass that the linear model misses?

**Result:** Not with plain OLS on these six features. Mean validation RMSE rose from 0.1163 g/L at degree 1 to 0.1328 at degree 2 and 0.2006 at degree 3, while training RMSE fell. Degree 1 was selected. This does not rule out nonlinear relationships in the data.

## Regularized Regression

Notebook: `regularized_regression/regularized_regression.ipynb`.

- [x] Study L1 and L2 penalties, vector norms, soft thresholding, and coordinate descent.
- [x] Derive the Ridge solution and work small Ridge and Lasso examples by hand.
- [x] Tune the polynomial degree and penalty strength with grouped cross-validation on the training data.
- [x] Compare Ridge and Lasso with the linear regression baseline and interpret limitations.

**Key question:** Can Ridge and Lasso reduce the overfitting seen in the polynomial models?

**Result:** Yes, in cross-validation. At degree 3, mean validation RMSE fell from 0.2006 g/L with plain OLS to 0.1105 with Lasso, which was the lowest of all the models and kept 6 of 83 polynomial features. The best Ridge model was degree 1, at 0.1145. On the test set, OLS still had the lowest RMSE (0.1004, compared with 0.1034 for Ridge and 0.1033 for Lasso), so the improvement did not carry over to those experiments.

## Next: Numerical Optimization and Gradient Descent

Revisit stable least-squares solvers, then implement gradient descent and compare it with the analytical and numerical solutions (stage 4 below).

## Roadmap

| Stage | Status | Mathematical focus | Implementation and research objective |
|---|---|---|---|
| 1. Linear regression and OLS | Completed | OLS objective, normal equations | NumPy and Scikit-learn baseline on the pond data |
| 2. Polynomial regression and grouped cross-validation | Completed | Polynomial features, design matrix, least squares | Compare degrees 1 to 3 on the same validation groups |
| 3. Regularized regression: Ridge and Lasso | Completed | L1/L2 penalties, norms, bias-variance tradeoff | Control complexity and tune penalties using grouped validation |
| 4. Numerical optimization and gradient descent | Up next | Matrix derivatives, gradients, conditioning, rank, QR and SVD | Revisit stable least-squares solvers; implement gradient descent and compare it with analytical/numerical solutions |
| 5. Neural networks: MLPs and backpropagation | Planned | Chain rule, activation functions, loss gradients | Implement a small MLP with backpropagation from scratch; compare with a library implementation and the earlier baselines |
| 6. Gaussian process regression | Planned | Probability distributions, covariance matrices, kernels, Cholesky factorization, conditioning, predictive mean and variance | Implement a small GP from scratch; compare with Scikit-learn; scale to the algae dataset as appropriate |
| 7. Bayesian optimization | Planned | Bayesian inference, exploration vs. exploitation, acquisition functions, constrained optimization | Implement an acquisition function on a simple test problem; explore feasible cultivation conditions using a validated surrogate |
| 8. Monod kinetics and mechanistic reactor modeling | Planned | Growth kinetics, biomass balances, time dependence | Build a mechanistic growth model and compare it with the pond data |
| 9. Hybrid and physics-informed machine learning | Planned | Constrained optimization, hybrid modeling | Investigate whether mechanistic equations or physical constraints can improve predictions; test ideas against established baselines |

Carried over from the earlier stage list, to pick up where they fit:

- Compare candidate models and KNN imputation choices; median imputation can be a simple comparator.
- Investigate whether weather, irradiance, initial biomass, and other measurements can improve predictions without leakage.

The ordering is flexible. We'll revisit mathematical prerequisites as they become useful rather than treating them as a separate course that must be completed first. Simple tree-based models may be considered as additional benchmarks if they help answer the research question.

## Mathematical Foundations to Revisit Along the Way

- Linear algebra: matrix operations, vector norms, rank, inverses, eigenvalues, QR, SVD, Cholesky.
- Calculus: partial derivatives, gradients, chain rule, matrix differentiation.
- Probability and statistics: distributions, covariance, conditional probability, uncertainty, and evaluation metrics.
- Numerical methods: stability, conditioning, floating-point precision, and iterative optimization.

## Research and Validation Rules

- Preserve the original datasets. Keep cleaned data separate from model-specific transformations.
- Keep the experimental identifiers and original row labels for traceability.
- Separate related experiments using groups; fit preprocessing on training data only, including within validation folds.
- Use identical validation splits and comparable metrics when comparing algorithms. Tune hyperparameters on training-side validation, not the test set.
- The original test groups have already informed exploratory cleaning and diagnostics. Treat those scores as exploratory. Reserve genuinely unseen experimental groups for final evaluation if feasible; otherwise explicitly report the evaluation limitation.
- Review outliers based on measurement quality and the scientific scope, not merely because they reduce model scores.
- Distinguish predictive associations from causal effects. A model fitted to historical observations cannot by itself establish that changing an operating condition improves cultivation.
- Before Bayesian optimization, define a meaningful objective (e.g., biomass productivity rather than concentration alone), practical constraints, and operating ranges. Validate recommendations experimentally; avoid unsupported extrapolation.

## Project Organization

Keep existing files and folders. Suggested future notebooks, created only when needed:

```text
Datasets/                 # Original datasets and documentation
initial_analysis/         # Exploratory work, cleaning, and initial theory
cleaned_data/             # Cleaned data with metadata retained
linear_regression/        # Completed baseline notebook
polynomial_regression/    # Completed degree comparison
regularized_regression/   # Completed Ridge and Lasso comparison
gaussian_process/         # Future
bayesian_optimization/    # Future
ML_ROADMAP.md
```

Progress is measured by the ability to explain a method, implement its essential steps, evaluate it fairly, and identify what it can and cannot tell us about the physical system — not by memorizing every command.
