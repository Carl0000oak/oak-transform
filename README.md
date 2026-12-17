# oak-transform

[English](#english) | [Português](#português) | [Español](#español) | [中文（简体）](#中文)

---

<a id="english"></a>

## English

`oak-transform` provides quantile-based asymmetric data transformations, manual or automated parameter selection, and numerical inverse transformation (`stats::uniroot` in R) for skewed continuous data, with implementations in **R** (`oaktransform` in `r-pkg/`) and **Python**.

### Repository Structure

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # adjust to your actual Python folder/module path
```

### Installation

#### R (`oaktransform`)

Install from GitHub using `remotes`:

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

Or load `oak.R` directly via `source()`:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

Install from GitHub (if packaged with `pyproject.toml` / `setup.py`):

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

Or clone the repository and import your module locally:

```bash
git clone [https://github.com/Carl0000oak/oak-transform.git](https://github.com/Carl0000oak/oak-transform.git)
cd oak-transform
```

```python
import sys

sys.path.append("python")  # adjust path if needed
```

### R Usage Examples

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Automatic fit (selects func and k maximizing Shapiro-Wilk W)
fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)

# Manual fit with built-in or custom function
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)
```

### R Main Functions

| Function | Description |
| :--- | :--- |
| `oak_default_funcs()` | Returns built-in functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Computes a positive scale from quantile spreads or range (`1.0` fallback). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Creates an `"oak_params"` object from finite numeric values in `x`. |
| `oak_transform_vec(x, params)` | Transforms numeric vector `x`, keeping non-finite values as `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Fits and applies a manually chosen transformation (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Selects `func` and `k` via Shapiro-Wilk `W` and transforms data (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Numerically inverts transformed values `y` using `stats::uniroot`. |

---

<a id="português"></a>

## Português

O `oak-transform` reúne transformações assimétricas baseadas em quantis, ajuste manual ou automático de parâmetros e inversão numérica (`stats::uniroot` no R) para dados contínuos assimétricos, com implementações em **R** (`oaktransform` em `r-pkg/`) e **Python**.

### Estrutura do Repositório

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # ajuste para o caminho real da sua pasta/módulo Python
```

### Instalação

#### R (`oaktransform`)

Instalar a partir do GitHub via `remotes`:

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

Ou carregar `oak.R` diretamente via `source()`:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

Instalar a partir do GitHub (caso o projeto tenha `pyproject.toml` ou `setup.py`):

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

Ou clonar o repositório e importar o módulo localmente:

```bash
git clone [https://github.com/Carl0000oak/oak-transform.git](https://github.com/Carl0000oak/oak-transform.git)
cd oak-transform
```

```python
import sys

sys.path.append("python")  # ajuste o caminho se necessário
```

### Exemplos de Uso em R

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Ajuste automático (escolhe func e k pelo maior W de Shapiro-Wilk)
fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)

# Ajuste manual com função padrão ou personalizada
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)
```

### Funções Principais em R

| Função | Descrição |
| :--- | :--- |
| `oak_default_funcs()` | Retorna as funções padrão (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Calcula uma escala positiva a partir de amplitudes interquantílicas ou amplitude total (`1.0` como alternativa). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Cria um objeto da classe `"oak_params"` a partir dos valores numéricos finitos de `x`. |
| `oak_transform_vec(x, params)` | Aplica a transformação ao vetor numérico `x`, mantendo valores não finitos como `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Ajusta e aplica uma transformação escolhida manualmente (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Seleciona `func` e `k` via Shapiro–Wilk `W` e transforma os dados (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Inverte numericamente os valores transformados `y` via `stats::uniroot`. |

---

<a id="español"></a>

## Español

`oak-transform` ofrece transformaciones asimétricas basadas en cuantiles, ajuste manual o automático de parámetros e inversión numérica (`stats::uniroot` en R) para datos continuos asimétricos, con implementaciones en **R** (`oaktransform` en `r-pkg/`) y **Python**.

### Estructura del Repositorio

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # ajusta a la ruta real de tu carpeta/módulo en Python
```

### Instalación

#### R (`oaktransform`)

Instalar desde GitHub con `remotes`:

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

O cargar `oak.R` directamente con `source()`:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

Instalar desde GitHub (si cuenta con `pyproject.toml` o `setup.py`):

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

O clonar el repositorio e importar el módulo localmente:

```bash
git clone [https://github.com/Carl0000oak/oak-transform.git](https://github.com/Carl0000oak/oak-transform.git)
cd oak-transform
```

```python
import sys

sys.path.append("python")  # ajusta la ruta si es necesario
```

### Ejemplos de Uso en R

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# Ajuste automático (selecciona func y k con mayor W de Shapiro-Wilk)
fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)

# Ajuste manual con función predefinida o personalizada
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)
```

### Funciones Principales en R

| Función | Descripción |
| :--- | :--- |
| `oak_default_funcs()` | Devuelve las funciones predeterminadas (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). |
| `oak_compute_scale(x)` | Calcula una escala positiva a partir de rangos intercuantílicos o amplitud total (`1.0` como respaldo). |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Crea un objeto `"oak_params"` a partir de valores numéricos finitos en `x`. |
| `oak_transform_vec(x, params)` | Aplica la transformación al vector numérico `x`, conservando no finitos como `NA_real_`. |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | Ajusta y aplica una transformación elegida manualmente (`"oak_manual"`). |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | Selecciona `func` y `k` mediante Shapiro–Wilk `W` y transforma los datos (`"oak_auto"`). |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Invierte numéricamente los valores transformados `y` con `stats::uniroot`. |

---

<a id="中文"></a>

## 中文（简体）

`oak-transform` 为偏态连续数据提供基于分位数的非对称数据变换、手动或自动参数拟合以及数值逆变换（R 中使用 `stats::uniroot`），同时包含 **R**（位于 `r-pkg/` 的 `oaktransform`）与 **Python** 实现。

### 仓库结构

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # 请按实际 Python 目录/模块路径调整
```

### 安装方法

#### R（`oaktransform`）

使用 `remotes` 从 GitHub 安装：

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

或直接使用 `source()` 加载 `oak.R`：

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

从 GitHub 安装（若包含 `pyproject.toml` 或 `setup.py`）：

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

或克隆仓库后在本地导入模块：

```bash
git clone [https://github.com/Carl0000oak/oak-transform.git](https://github.com/Carl0000oak/oak-transform.git)
cd oak-transform
```

```python
import sys

sys.path.append("python")  # 如有需要请调整路径
```

### R 使用示例

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

# 自动拟合（按最大 Shapiro-Wilk W 选择 func 与 k）
fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)

# 使用内置函数或自定义函数进行手动拟合
fit_man <- oak_manual_fit(x, func = "log1p_010", k = 1.0, c = 0.10, eps0 = 1e-9)
z_man <- oak_manual_transform(fit_man, x)
x_rec_man <- oak_inverse_transform(fit_man, z_man)
```

### R 核心函数一览

| 函数 | 说明 |
| :--- | :--- |
| `oak_default_funcs()` | 返回内置函数列表（`pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh`）。 |
| `oak_compute_scale(x)` | 根据分位数间距或极差计算正尺度值（回退值为 `1.0`）。 |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | 根据 `x` 中的有限数值构建 `"oak_params"` 对象。 |
| `oak_transform_vec(x, params)` | 对数值向量 `x` 应用变换，非有限值保持为 `NA_real_`。 |
| `oak_manual_fit(...)` / `oak_manual_transform(model, newdata)` | 拟合并应用手动指定的变换（`"oak_manual"`）。 |
| `oak_auto_fit(...)` / `oak_auto_transform(model, newdata)` | 通过 Shapiro–Wilk `W` 统计量选择 `func` 和 `k` 并变换数据（`"oak_auto"`）。 |
| `oak_inverse_transform(model, y, tol = 1e-10)` | 使用 `stats::uniroot` 将变换后的值 `y` 数值反算回原始尺度。 |
