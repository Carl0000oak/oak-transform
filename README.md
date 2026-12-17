# oak-transform

[English](#english) | [Português](#português) | [Español](#español) | [中文（简体）](#中文)

---

<a id="english"></a>

## English

`oak-transform` provides quantile-based asymmetric transformations, manual or automated parameter selection, and numerical inverse transformation (`stats::uniroot` in R) for skewed continuous data across **R** (`oaktransform` in `r-pkg/`) and **Python**.

### Repository Structure

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # adjust to your Python module/package path
```

### Installation

#### R (`oaktransform`)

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

Or load `oak.R` directly without installing the package:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

```python
import sys

sys.path.append("python")  # adjust path to your Python module
```

### R Functions Explained

| R Function | How It Works |
| :--- | :--- |
| `oak_default_funcs()` | Returns the default list of transformation functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) applied on non-negative inputs (`pmax(u, 0)`). |
| `oak_compute_scale(x)` | Estimates a positive scale from finite values in `x` using quantile spreads (`q75 - q25`, `q90 - q10`, `q95 - q05`, `q99 - q01`), falling back to `max(x) - min(x)` or `1.0`. |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Computes quantiles `q1`, `q2`, `q3`, scale, and asymmetric spacing/tail bounds (`d32`, `d21`, `d_plus`, `d_minus`), returning an `"oak_params"` object. |
| `oak_transform_vec(x, params)` | Maps finite values of `x` around median `q2` and quartiles `q1`/`q3` multiplied by `fn(abs(xv - q2) / scale)`, keeping non-finite values as `NA_real_`. |
| `oak_manual_fit(x, func, k, c, eps0, funcs)` / `oak_manual_transform(model, newdata)` | Fits a chosen named or custom function (`func = "pot_025"` by default) into an `"oak_manual"` object and transforms `newdata`. |
| `oak_auto_fit(x, ks, c, eps0, funcs)` / `oak_auto_transform(model, newdata)` | Tests candidate `funcs` across `ks` (`c(0.5, 1.0, 2.0)` by default), picks the pair maximizing Shapiro–Wilk `W` (`3` to `5000` finite values), and returns an `"oak_auto"` model. |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Expands a search bracket around `q2` and solves for `x` given `y` using `stats::uniroot`. |

### Python Functions Explained

> Replace the placeholders below with the exact function/class names and signatures from your Python implementation.

- **Default / custom base functions:** Define the candidate transformation functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`, or custom callables).
- **Scale & parameter estimation:** Compute quantile anchors (`q1`, `q2`, `q3`), scale, and spacing/tail parameters (`k`, `c`, `eps0`).
- **Forward transformation:** Transform arrays/series while handling missing (`NaN`) or non-finite values consistently.
- **Manual & automatic fitting:** Support explicit function/parameter selection as well as automated candidate selection.
- **Inverse transformation:** Map transformed values back to the original scale within numerical tolerance.

### R Usage Example

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)
```

---

<a id="português"></a>

## Português

O `oak-transform` reúne transformações assimétricas baseadas em quantis, ajuste manual ou automático de parâmetros e inversão numérica (`stats::uniroot` no R) para dados contínuos assimétricos em **R** (`oaktransform` em `r-pkg/`) e **Python**.

### Estrutura do Repositório

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # ajuste para o caminho do seu módulo/pacote Python
```

### Instalação

#### R (`oaktransform`)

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

Ou carregue `oak.R` diretamente sem instalar o pacote:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

```python
import sys

sys.path.append("python")  # ajuste o caminho para o seu módulo Python
```

### Explicação das Funções em R

| Função em R | Como Funciona |
| :--- | :--- |
| `oak_default_funcs()` | Retorna a lista padrão de funções (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) aplicadas sobre valores não negativos (`pmax(u, 0)`). |
| `oak_compute_scale(x)` | Estima uma escala positiva a partir dos valores finitos de `x` usando amplitudes interquantílicas (`q75 - q25`, `q90 - q10`, `q95 - q05`, `q99 - q01`), com fallback para `max(x) - min(x)` ou `1.0`. |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Calcula os quantis `q1`, `q2`, `q3`, a escala e os limites assimétricos de espaçamento/cauda (`d32`, `d21`, `d_plus`, `d_minus`), retornando um objeto `"oak_params"`. |
| `oak_transform_vec(x, params)` | Mapeia valores finitos de `x` em torno da mediana `q2` e dos quartis `q1`/`q3` multiplicados por `fn(abs(xv - q2) / scale)`, mantendo valores não finitos como `NA_real_`. |
| `oak_manual_fit(x, func, k, c, eps0, funcs)` / `oak_manual_transform(model, newdata)` | Ajusta uma função escolhida por nome ou função própria (`func = "pot_025"` por padrão) em um objeto `"oak_manual"` e transforma `newdata`. |
| `oak_auto_fit(x, ks, c, eps0, funcs)` / `oak_auto_transform(model, newdata)` | Testa as funções em `funcs` nos valores de `ks` (`c(0.5, 1.0, 2.0)` por padrão), escolhe a dupla com maior estatística `W` de Shapiro–Wilk (`3` a `5000` valores finitos) e retorna um modelo `"oak_auto"`. |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Expande um intervalo ao redor de `q2` e resolve a inversa de `y` para `x` usando `stats::uniroot`. |

### Explicação das Funções em Python

> Substitua os itens abaixo pelos nomes exatos de funções/classes e assinaturas da sua implementação em Python.

- **Funções-base padrão ou personalizadas:** Definem as funções candidatas (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh` ou funções definidas pelo usuário).
- **Estimativa de escala e parâmetros:** Calculam os quantis de referência (`q1`, `q2`, `q3`), a escala e os parâmetros de cauda/espaçamento (`k`, `c`, `eps0`).
- **Transformação direta:** Aplicam a transformação em arrays/séries tratando valores ausentes (`NaN`) ou não finitos de forma consistente.
- **Ajuste manual e automático:** Permitem escolher função e parâmetros manualmente ou selecionar automaticamente entre candidatas.
- **Transformação inversa:** Recuperam a escala original a partir dos valores transformados dentro da tolerância numérica.

### Exemplo de Uso em R

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)
```

---

<a id="español"></a>

## Español

`oak-transform` ofrece transformaciones asimétricas basadas en cuantiles, ajuste manual o automático de parámetros e inversión numérica (`stats::uniroot` en R) para datos continuos asimétricos en **R** (`oaktransform` en `r-pkg/`) y **Python**.

### Estructura del Repositorio

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # ajusta a la ruta de tu módulo/paquete en Python
```

### Instalación

#### R (`oaktransform`)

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

O carga `oak.R` directamente sin instalar el paquete:

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

```python
import sys

sys.path.append("python")  # ajusta la ruta a tu módulo en Python
```

### Explicación de Funciones en R

| Función en R | Funcionamiento |
| :--- | :--- |
| `oak_default_funcs()` | Devuelve la lista predeterminada de funciones (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) aplicadas sobre entradas no negativas (`pmax(u, 0)`). |
| `oak_compute_scale(x)` | Estima una escala positiva a partir de valores finitos en `x` usando rangos intercuantílicos (`q75 - q25`, `q90 - q10`, `q95 - q05`, `q99 - q01`), con respaldo en `max(x) - min(x)` o `1.0`. |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Calcula los cuantiles `q1`, `q2`, `q3`, la escala y los límites asimétricos de espaciado/cola (`d32`, `d21`, `d_plus`, `d_minus`), devolviendo un objeto `"oak_params"`. |
| `oak_transform_vec(x, params)` | Transforma valores finitos de `x` alrededor de la mediana `q2` y los cuartiles `q1`/`q3` multiplicados por `fn(abs(xv - q2) / scale)`, manteniendo no finitos como `NA_real_`. |
| `oak_manual_fit(x, func, k, c, eps0, funcs)` / `oak_manual_transform(model, newdata)` | Ajusta una función elegida por nombre o personalizada (`func = "pot_025"` por defecto) en un objeto `"oak_manual"` y transforma `newdata`. |
| `oak_auto_fit(x, ks, c, eps0, funcs)` / `oak_auto_transform(model, newdata)` | Evalúa las funciones en `funcs` sobre `ks` (`c(0.5, 1.0, 2.0)` por defecto), elige la pareja que maximiza el estadístico `W` de Shapiro–Wilk (`3` a `5000` valores finitos) y devuelve un modelo `"oak_auto"`. |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Amplía un intervalo alrededor de `q2` y resuelve la inversa de `y` hacia `x` mediante `stats::uniroot`. |

### Explicación de Funciones en Python

> Sustituye los elementos siguientes por los nombres exactos de funciones/clases y firmas de tu implementación en Python.

- **Funciones base predefinidas o personalizadas:** Definen las funciones candidatas (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh` o funciones definidas por el usuario).
- **Estimación de escala y parámetros:** Calculan los cuantiles de referencia (`q1`, `q2`, `q3`), la escala y los parámetros de cola/espaciado (`k`, `c`, `eps0`).
- **Transformación directa:** Aplican la transformación a arreglos/series manejando valores faltantes (`NaN`) o no finitos de forma consistente.
- **Ajuste manual y automático:** Permiten elegir función y parámetros manualmente o seleccionar automáticamente entre candidatas.
- **Transformación inversa:** Recuperan la escala original a partir de los valores transformados dentro de la tolerancia numérica.

### Ejemplo de Uso en R

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)
```

---

<a id="中文"></a>

## 中文（简体）

`oak-transform` 在 **R**（位于 `r-pkg/` 的 `oaktransform`）与 **Python** 中为偏态连续数据提供基于分位数的非对称变换、手动或自动参数拟合以及数值逆变换（R 中使用 `stats::uniroot`）。

### 仓库结构

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # 请按实际 Python 模块/包路径调整
```

### 安装方法

#### R（`oaktransform`）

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

或直接通过 `source()` 加载 `oak.R`（无需安装包）：

```r
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

#### Python

```bash
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

```python
import sys

sys.path.append("python")  # 请按实际 Python 模块路径调整
```

### R 函数说明

| R 函数 | 工作原理 |
| :--- | :--- |
| `oak_default_funcs()` | 返回默认变换函数列表（`pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh`），作用于非负输入（`pmax(u, 0)`）。 |
| `oak_compute_scale(x)` | 基于 `x` 中的有限值与分位数间距（`q75 - q25`、`q90 - q10`、`q95 - q05`、`q99 - q01`）估计正尺度，必要时回退至 `max(x) - min(x)` 或 `1.0`。 |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | 计算分位数 `q1`、`q2`、`q3`、尺度以及非对称间距/尾部边界（`d32`、`d21`、`d_plus`、`d_minus`），返回 `"oak_params"` 对象。 |
| `oak_transform_vec(x, params)` | 围绕中位数 `q2` 与四分位数 `q1`/`q3` 并结合 `fn(abs(xv - q2) / scale)` 变换 `x` 的有限值，非有限值保持为 `NA_real_`。 |
| `oak_manual_fit(x, func, k, c, eps0, funcs)` / `oak_manual_transform(model, newdata)` | 将指定的内置或自定义函数（默认 `func = "pot_025"`）拟合为 `"oak_manual"` 对象并对 `newdata` 进行变换。 |
| `oak_auto_fit(x, ks, c, eps0, funcs)` / `oak_auto_transform(model, newdata)` | 在 `ks`（默认 `c(0.5, 1.0, 2.0)`）上评估 `funcs` 中的候选函数，选择使 Shapiro–Wilk `W`（`3` 至 `5000` 个有限值）最大的组合并返回 `"oak_auto"` 模型。 |
| `oak_inverse_transform(model, y, tol = 1e-10)` | 在 `q2` 周围扩展搜索区间，并使用 `stats::uniroot` 将 `y` 反算回原始尺度 `x`。 |

### Python 函数说明

> 请将以下条目替换为 Python 实现中的真实函数/类名与参数签名。

- **内置或自定义基函数：** 定义候选变换函数（如 `pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh` 或用户自定义函数）。
- **尺度与参数估计：** 计算分位数锚点（`q1`、`q2`、`q3`）、尺度以及尾部/间距参数（`k`、`c`、`eps0`）。
- **正向变换：** 对数组或序列执行变换，并一致处理缺失值（`NaN`）或非有限值。
- **手动与自动拟合：** 支持显式指定函数与参数，或在候选组合之间自动挑选。
- **逆向变换：** 在给定数值容差下将变换结果还原回原始尺度。

### R 使用示例

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice

z_auto <- oak_auto_transform(fit_auto, x)
x_rec_auto <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec_auto), na.rm = TRUE)
```
