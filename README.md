# oak-transform
Markdown# oak-transform

`oaktransform` is an R package in `r-pkg/` providing quantile-based asymmetric data transformations, manual or automated parameter selection, and numerical inverse transformation (`uniroot`) for skewed continuous data.

## Features

- **Quantile-anchored asymmetric mapping (`oak_fit_params`, `oak_transform_vec`):** Computes lower (`q1`), median (`q2`), and upper (`q3`) quantiles along with a scale estimate (`oak_compute_scale`) and spacing/tail parameters (`k`, `c`, `eps0`).
- **Built-in transformation functions (`oak_default_funcs`):** Includes `pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, and `tanh`, or custom user-supplied functions.
- **Manual fitting & transformation (`oak_manual_fit`, `oak_manual_transform`):** Fits a specified built-in or custom function (`func = "pot_025"` by default) and applies it to training or new data (`newdata`).
- **Automated selection (`oak_auto_fit`, `oak_auto_transform`):** Evaluates candidate functions in `funcs` across `ks = c(0.5, 1.0, 2.0)` and selects the combination maximizing the Shapiro–Wilk `W` statistic (`stats::shapiro.test`) on finite transformed values (for 3 to 5,000 observations).
- **Numerical inversion (`oak_inverse_transform`):** Expands a bracket around `q2` and solves for the inverse mapping with `stats::uniroot` (`tol = 1e-10` by default).

## Repository Structure

```text
oak-transform/
└── r-pkg/
    ├── DESCRIPTION
    ├── NAMESPACE
    └── R/
        └── oak.R
InstallationInstall from GitHub (remotes)R# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)

library(oaktransform)
Direct source (without package installation)Rsource("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
Usage Examples1. Automatic fit, transform, and inverse reconstructionRlibrary(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Fit automatically over candidate functions and k values
fit_auto <- oak_auto_fit(x)
fit_auto$choice

# Transform training and new data
z_train <- oak_auto_transform(fit_auto, x)
z_new <- oak_auto_transform(fit_auto, c(0.5, 2.5, 8.0, NA_real_))

# Reconstruct original scale
x_rec <- oak_inverse_transform(fit_auto, z_train)
max(abs(x - x_rec), na.rm = TRUE)
2. Manual fit with a built-in or custom functionR# Using a built-in function name
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)

# Using a custom function
custom_fn <- function(u) log1p(pmax(u, 0) / 0.25)
fit_custom <- oak_manual_fit(x, func = custom_fn, k = 1.0)
z_custom <- oak_manual_transform(fit_custom, x)
Main FunctionsFunctionDescriptionoak_default_funcs()Returns the default list of transformation functions (pot_025, pot_050, log1p_010, log1p_003, asinh_003, tanh).oak_compute_scale(x)Computes a positive scale value from quantile spreads or range (1.0 fallback).oak_fit_params(x, fn, func_name, k, c, eps0)Builds an "oak_params" object from finite numeric values in x.oak_transform_vec(x, params)Applies the fitted transformation to a numeric vector x, preserving non-finite entries as NA_real_.oak_manual_fit(...) / oak_manual_transform(model, newdata)Fits and applies a manually chosen transformation ("oak_manual").oak_auto_fit(...) / oak_auto_transform(model, newdata)Selects func and k via Shapiro–Wilk W and applies the fitted model ("oak_auto").oak_inverse_transform(model, y, tol = 1e-10)Numerically inverts transformed values y back to the original scale using stats::uniroot.Notes & Limitationsoak_auto_fit() evaluates Shapiro–Wilk normality on transformed samples with 3 to 5,000 finite values; if no candidate yields a finite W in that range, it falls back to the first entry in funcs and ks[1].oak_inverse_transform() performs root-finding per element with stats::uniroot, so very large vectors or extreme tail targets may take longer to evaluate.
