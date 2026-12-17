# oak-transform

[English](#english) | [Português](#português) | [Español](#español) | [中文（简体）](#中文)

---

<a id="english"></a>

## English

`oaktransform` is an R package in `r-pkg/` providing quantile-based asymmetric data transformations, manual or automated parameter selection, and numerical inverse transformation (`stats::uniroot`) for skewed continuous data.

### Features

- **Quantile-anchored asymmetric mapping (`oak_fit_params`, `oak_transform_vec`):** Computes lower (`q1`), median (`q2`), and upper (`q3`) quantiles along with a scale estimate (`oak_compute_scale`) and spacing/tail parameters (`k`, `c`, `eps0`).
- **Built-in transformation functions (`oak_default_funcs`):** Includes `pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, and `tanh`, or custom user-supplied functions.
- **Manual fitting & transformation (`oak_manual_fit`, `oak_manual_transform`):** Fits a specified built-in or custom function (`func = "pot_025"` by default) and applies it to training or new data (`newdata`).
- **Automated selection (`oak_auto_fit`, `oak_auto_transform`):** Evaluates candidate functions in `funcs` across `ks = c(0.5, 1.0, 2.0)` and selects the combination maximizing the Shapiro–Wilk `W` statistic (`stats::shapiro.test`) on finite transformed values (for 3 to 5,000 observations).
- **Numerical inversion (`oak_inverse_transform`):** Expands a bracket around `q2` and solves for the inverse mapping with `stats::uniroot` (`tol = 1e-10` by default).

### Repository Structure

```text
oak-transform/
└── r-pkg/
    ├── DESCRIPTION
    ├── NAMESPACE
    └── R/
        └── oak.R
```

### Installation

#### Install from GitHub (`remotes`)

```r
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)

library(oaktransform)
```

#### Direct source (without package installation)

```r
source("https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R")
```

### Usage Examples

#### 1. Automatic fit, transform, and inverse reconstruction

```r
library(oaktransform)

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
```

#### 2. Manual fit with a built-in or custom function

```r
# Using a built-in function name
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)

# Using a custom function
custom_fn <- function(u) log1p(pmax(u, 0) / 0.25)
fit_custom <- oak_manual_fit(x, func = custom_fn, k = 1.0)
z_custom <- oak_manual_transform(fit_custom, x)
```

### Main Functions

| Function | Description |
| :--- | :--- |
| `oak_default_funcs()` | Returns the default list of transformation functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Computes a positive scale value from quantile spreads or range (`1.0` fallback). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Builds an `"oak_params"` object from finite numeric values in `x`. |
| `oak_transform_vec(x, params)` | Applies the fitted transformation to a numeric vector `x`, preserving non-finite entries as `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Fits and applies a manually chosen transformation (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Selects `func` and `k` via Shapiro–Wilk `W` and applies the fitted model (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Numerically inverts transformed values `y` back to the original scale using `stats::uniroot`. |

### Notes & Limitations

- `oak_auto_fit()` evaluates Shapiro–Wilk normality on transformed samples with 3 to 5,000 finite values; if no candidate yields a finite `W` in that range, it falls back to the first entry in `funcs` and `ks[1]`.
- `oak_inverse_transform()` performs root-finding per element with `stats::uniroot`, so very large vectors or extreme tail targets may take longer to evaluate.

---

<a id="português"></a>

## Português

O `oaktransform` é um pacote em R localizado em `r-pkg/` que fornece transformações assimétricas baseadas em quantis, ajuste manual ou automático de parâmetros e inversão numérica (`stats::uniroot`) para dados contínuos assimétricos.

### Funcionalidades

- **Mapeamento assimétrico ancorado em quantis (`oak_fit_params`, `oak_transform_vec`):** Calcula os quantis inferior (`q1`), mediana (`q2`) e superior (`q3`), além da estimativa de escala (`oak_compute_scale`) e parâmetros de cauda/espaçamento (`k`, `c`, `eps0`).
- **Funções de transformação padrão (`oak_default_funcs`):** Inclui `pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003` e `tanh`, além de permitir funções personalizadas.
- **Ajuste e transformação manuais (`oak_manual_fit`, `oak_manual_transform`):** Ajusta uma função padrão ou personalizada (`func = "pot_025"` por padrão) e aplica aos dados de treino ou a novos dados (`newdata`).
- **Seleção automática (`oak_auto_fit`, `oak_auto_transform`):** Avalia as funções em `funcs` ao longo de `ks = c(0.5, 1.0, 2.0)` e seleciona a combinação que maximiza a estatística `W` de Shapiro–Wilk (`stats::shapiro.test`) sobre valores finitos transformados (para amostras de 3 a 5.000 observações).
- **Inversão numérica (`oak_inverse_transform`):** Expande um intervalo ao redor de `q2` e encontra a raiz inversa com `stats::uniroot` (`tol = 1e-10` por padrão).

### Estrutura do Repositório

```text
oak-transform/
└── r-pkg/
    ├── DESCRIPTION
    ├── NAMESPACE
    └── R/
        └── oak.R
```

### Instalação

#### Instalar a partir do GitHub (`remotes`)

```r
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)

library(oaktransform)
```

#### Carregar diretamente via `source()` (sem instalar o pacote)

```r
source("https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R")
```

### Exemplos de Uso

#### 1. Ajuste automático, transformação e reconstrução inversa

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Ajuste automático entre funções candidatas e valores de k
fit_auto <- oak_auto_fit(x)
fit_auto$choice

# Transformação nos dados de treino e em novos dados
z_train <- oak_auto_transform(fit_auto, x)
z_new <- oak_auto_transform(fit_auto, c(0.5, 2.5, 8.0, NA_real_))

# Reconstrução na escala original
x_rec <- oak_inverse_transform(fit_auto, z_train)
max(abs(x - x_rec), na.rm = TRUE)
```

#### 2. Ajuste manual com função padrão ou personalizada

```r
# Usando o nome de uma função padrão
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)

# Usando uma função personalizada
custom_fn <- function(u) log1p(pmax(u, 0) / 0.25)
fit_custom <- oak_manual_fit(x, func = custom_fn, k = 1.0)
z_custom <- oak_manual_transform(fit_custom, x)
```

### Funções Principais

| Função | Descrição |
| :--- | :--- |
| `oak_default_funcs()` | Retorna a lista padrão de funções de transformação (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Calcula uma escala positiva a partir de amplitudes interquantílicas ou amplitude total (`1.0` como alternativa). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Cria um objeto da classe `"oak_params"` a partir dos valores numéricos finitos de `x`. |
| `oak_transform_vec(x, params)` | Aplica a transformação ajustada a um vetor numérico `x`, mantendo entradas não finitas como `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Ajusta e aplica uma transformação escolhida manualmente (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Seleciona `func` e `k` via estatística `W` de Shapiro–Wilk e aplica o modelo (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Inverte numericamente os valores transformados `y` de volta à escala original via `stats::uniroot`. |

### Observações e Limitações

- `oak_auto_fit()` avalia a normalidade via Shapiro–Wilk em amostras transformadas com 3 a 5.000 valores finitos; caso nenhuma candidata gere `W` finito nessa faixa, utiliza a primeira entrada de `funcs` e `ks[1]`.
- `oak_inverse_transform()` executa busca de raiz elemento a elemento com `stats::uniroot`, portanto vetores muito grandes ou alvos extremos nas caudas podem exigir mais tempo de execução.

---

<a id="español"></a>

## Español

`oaktransform` es un paquete de R ubicado en `r-pkg/` que ofrece transformaciones asimétricas basadas en cuantiles, ajuste manual o automático de parámetros e inversión numérica (`stats::uniroot`) para datos continuos asimétricos.

### Características

- **Mapeo asimétrico anclado en cuantiles (`oak_fit_params`, `oak_transform_vec`):** Calcula los cuantiles inferior (`q1`), mediana (`q2`) y superior (`q3`), junto con una estimación de escala (`oak_compute_scale`) y parámetros de espaciado/cola (`k`, `c`, `eps0`).
- **Funciones de transformación predefinidas (`oak_default_funcs`):** Incluye `pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003` y `tanh`, además de admitir funciones personalizadas.
- **Ajuste y transformación manuales (`oak_manual_fit`, `oak_manual_transform`):** Ajusta una función predefinida o personalizada (`func = "pot_025"` por defecto) y la aplica a datos de entrenamiento o a nuevos datos (`newdata`).
- **Selección automática (`oak_auto_fit`, `oak_auto_transform`):** Evalúa las funciones de `funcs` en `ks = c(0.5, 1.0, 2.0)` y elige la combinación que maximiza el estadístico `W` de Shapiro–Wilk (`stats::shapiro.test`) sobre valores finitos transformados (para muestras de 3 a 5.000 observaciones).
- **Inversión numérica (`oak_inverse_transform`):** Expande un intervalo alrededor de `q2` y resuelve la raíz inversa con `stats::uniroot` (`tol = 1e-10` por defecto).

### Estructura del Repositorio

```text
oak-transform/
└── r-pkg/
    ├── DESCRIPTION
    ├── NAMESPACE
    └── R/
        └── oak.R
```

### Instalación

#### Instalar desde GitHub (`remotes`)

```r
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)

library(oaktransform)
```

#### Cargar directamente con `source()` (sin instalar el paquete)

```r
source("https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R")
```

### Ejemplos de Uso

#### 1. Ajuste automático, transformación y reconstrucción inversa

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Ajuste automático entre funciones candidatas y valores de k
fit_auto <- oak_auto_fit(x)
fit_auto$choice

# Transformación en datos de entrenamiento y nuevos datos
z_train <- oak_auto_transform(fit_auto, x)
z_new <- oak_auto_transform(fit_auto, c(0.5, 2.5, 8.0, NA_real_))

# Reconstrucción a la escala original
x_rec <- oak_inverse_transform(fit_auto, z_train)
max(abs(x - x_rec), na.rm = TRUE)
```

#### 2. Ajuste manual con función predefinida o personalizada

```r
# Con el nombre de una función predefinida
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)

# Con una función personalizada
custom_fn <- function(u) log1p(pmax(u, 0) / 0.25)
fit_custom <- oak_manual_fit(x, func = custom_fn, k = 1.0)
z_custom <- oak_manual_transform(fit_custom, x)
```

### Funciones Principales

| Función | Descripción |
| :--- | :--- |
| `oak_default_funcs()` | Devuelve la lista predeterminada de funciones de transformación (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Calcula una escala positiva a partir de rangos intercuantílicos o amplitud total (`1.0` como respaldo). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Construye un objeto de clase `"oak_params"` a partir de valores numéricos finitos en `x`. |
| `oak_transform_vec(x, params)` | Aplica la transformación ajustada a un vector numérico `x`, conservando entradas no finitas como `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Ajusta y aplica una transformación elegida manualmente (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Selecciona `func` y `k` mediante el estadístico `W` de Shapiro–Wilk y aplica el modelo (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Invierte numéricamente los valores transformados `y` hacia la escala original con `stats::uniroot`. |

### Notas y Limitaciones

- `oak_auto_fit()` evalúa la normalidad con Shapiro–Wilk en muestras transformadas de 3 a 5.000 valores finitos; si ninguna candidata produce un `W` finito en ese rango, recurre a la primera entrada de `funcs` y a `ks[1]`.
- `oak_inverse_transform()` busca la raíz elemento por elemento con `stats::uniroot`, por lo que vectores muy grandes o valores extremos en las colas pueden tardar más.

---

<a id="中文"></a>

## 中文（简体）

`oaktransform` 是位于 `r-pkg/` 目录下的 R 语言包，为偏态连续数据提供基于分位数的非对称数据变换、手动或自动参数拟合以及数值逆变换（`stats::uniroot`）。

### 主要特性

- **基于分位数的非对称映射（`oak_fit_params`、`oak_transform_vec`）：** 计算下四分位数（`q1`）、中位数（`q2`）和上四分位数（`q3`），结合尺度估计（`oak_compute_scale`）及间距/尾部参数（`k`、`c`、`eps0`）。
- **内置变换函数（`oak_default_funcs`）：** 包含 `pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003` 和 `tanh`，也支持传入自定义函数。
- **手动拟合与变换（`oak_manual_fit`、`oak_manual_transform`）：** 按指定内置函数或自定义函数（默认 `func = "pot_025"`）进行拟合，并应用于训练集或新数据（`newdata`）。
- **自动选择（`oak_auto_fit`、`oak_auto_transform`）：** 在 `ks = c(0.5, 1.0, 2.0)` 上评估 `funcs` 中的候选函数，并选择使变换后有限值（样本量范围为 3 到 5,000）的 Shapiro–Wilk 统计量 `W`（`stats::shapiro.test`）最大的组合。
- **数值逆变换（`oak_inverse_transform`）：** 在 `q2` 周围扩展搜索区间，并使用 `stats::uniroot`（默认 `tol = 1e-10`）求解逆变换结果。

### 仓库结构

```text
oak-transform/
└── r-pkg/
    ├── DESCRIPTION
    ├── NAMESPACE
    └── R/
        └── oak.R
```

### 安装方法

#### 从 GitHub 安装（`remotes`）

```r
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)

library(oaktransform)
```

#### 直接使用 `source()` 加载（无需安装包）

```r
source("https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R")
```

### 使用示例

#### 1. 自动拟合、变换与逆向重建

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# 在候选函数与 k 值之间自动拟合
fit_auto <- oak_auto_fit(x)
fit_auto$choice

# 对训练数据和新数据进行变换
z_train <- oak_auto_transform(fit_auto, x)
z_new <- oak_auto_transform(fit_auto, c(0.5, 2.5, 8.0, NA_real_))

# 还原到原始尺度
x_rec <- oak_inverse_transform(fit_auto, z_train)
max(abs(x - x_rec), na.rm = TRUE)
```

#### 2. 使用内置函数或自定义函数进行手动拟合

```r
# 使用内置函数名称
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)

# 使用自定义函数
custom_fn <- function(u) log1p(pmax(u, 0) / 0.25)
fit_custom <- oak_manual_fit(x, func = custom_fn, k = 1.0)
z_custom <- oak_manual_transform(fit_custom, x)
```

### 核心函数一览

| 函数 | 说明 |
| :--- | :--- |
| `oak_default_funcs()` | 返回默认变换函数列表（`pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh`）。 |
| `oak_compute_scale(x)` | 根据分位数间距或极差计算正尺度值（回退值为 `1.0`）。 |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | 根据 `x` 中的有限数值构建 `"oak_params"` 对象。 |
| `oak_transform_vec(x, params)` | 对数值向量 `x` 应用已拟合的变换，非有限值保持为 `NA_real_`。 |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | 拟合并应用手动指定的变换（`"oak_manual"`）。 |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | 通过 Shapiro–Wilk `W` 统计量选择 `func` 和 `k`，并应用模型（`"oak_auto"`）。 |
| `oak_inverse_transform(model, y, tol = 1e-10)` | 使用 `stats::uniroot` 将变换后的值 `y` 数值反算回原始尺度。 |

### 注意事项与限制

- `oak_auto_fit()` 仅在有限变换值数量介于 3 到 5,000 之间时计算 Shapiro–Wilk 正态性检验；若无候选组合在该范围内得到有限的 `W`，则回退至 `funcs` 第一项与 `ks[1]`。
- `oak_inverse_transform()` 对每个元素调用 `stats::uniroot` 求解根，因此向量很长或目标值位于极端尾部时耗时可能较长。
