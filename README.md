# oak-transform

[English](#english) | [Português](#português) | [Español](#español) | [Français](#français) | [中文（简体）](#中文)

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

```r
# R package from GitHub
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)
library(oaktransform)

# Or load oak.R directly
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

```bash
# Python (if packaged) or clone for local import
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

### R Functions Explained & How to Call

| Function | What It Does | Example Call |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Returns built-in functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) on non-negative inputs. | `funcs <- oak_default_funcs()` |
| `oak_compute_scale(x)` | Estimates positive scale from quantile spreads or range (`1.0` fallback). | `s <- oak_compute_scale(x)` |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Builds `"oak_params"` from finite numeric values in `x`. | `p <- oak_fit_params(x, funcs$pot_025, "pot_025", 1.0, 0.1, 1e-9)` |
| `oak_transform_vec(x, params)` | Transforms `x` around median `q2` and quartiles `q1`/`q3`, keeping non-finite values as `NA_real_`. | `z <- oak_transform_vec(x, p)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Fits a chosen named or custom function (`"oak_manual"`) and applies to `newdata`. | `m <- oak_manual_fit(x, func = "log1p_010", k = 1.0)`<br>`z <- oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Selects `func` and `k` maximizing Shapiro–Wilk `W` (`3` to `5000` finite values) and transforms data. | `m_auto <- oak_auto_fit(x)`<br>`z_auto <- oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Numerically inverts `y` back to original scale with `stats::uniroot`. | `x_rec <- oak_inverse_transform(m_auto, z_auto)` |

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice
z_auto <- oak_auto_transform(fit_auto, x)
x_rec <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec), na.rm = TRUE)
```

### Python Functions Explained & How to Call

> Replace example names below with your exact Python module/function names once finalized.

| Python Function (example) | What It Does | Example Call |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Returns dictionary of built-in functions (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). | `funcs = oak_default_funcs()` |
| `oak_compute_scale(x)` | Computes scale from quantile spreads or range (`1.0` fallback). | `s = oak_compute_scale(x)` |
| `oak_fit_params(x, fn, ...)` | Computes quantiles (`q1`, `q2`, `q3`), scale, and spacing/tail parameters (`k`, `c`, `eps0`). | `params = oak_fit_params(x, funcs["pot_025"], func_name="pot_025", k=1.0)` |
| `oak_transform_vec(x, params)` | Applies asymmetric mapping to array/series `x`, preserving `NaN`/non-finite values. | `z = oak_transform_vec(x, params)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Fits a named or custom callable and transforms `newdata`. | `m = oak_manual_fit(x, func="log1p_010", k=1.0)`<br>`z = oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Evaluates candidate functions and `k` values, returning best fit and transformed array. | `m_auto = oak_auto_fit(x, ks=[0.5, 1.0, 2.0])`<br>`z_auto = oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol=1e-10)` | Numerically inverts `y` back to original scale. | `x_rec = oak_inverse_transform(m_auto, z_auto, tol=1e-10)` |

```python
import numpy as np

# from your_python_module import oak_auto_fit, oak_auto_transform, oak_inverse_transform

rng = np.random.default_rng(42)
x = rng.lognormal(mean=1.0, sigma=0.9, size=150)

m_auto = oak_auto_fit(x)
z_auto = oak_auto_transform(m_auto, x)
x_rec = oak_inverse_transform(m_auto, z_auto)
print(np.nanmax(np.abs(x - x_rec)))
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

```r
# Pacote R a partir do GitHub
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)
library(oaktransform)

# Ou carregar oak.R diretamente
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

```bash
# Python (se empacotado) ou clonar para importação local
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

### Funções em R Explicadas e Como Chamar

| Função | O Que Faz | Exemplo de Chamada |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Retorna funções padrão (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) em entradas não negativas. | `funcs <- oak_default_funcs()` |
| `oak_compute_scale(x)` | Estima escala positiva a partir de amplitudes interquantílicas ou amplitude total (`1.0` como fallback). | `s <- oak_compute_scale(x)` |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Cria objeto `"oak_params"` a partir dos valores finitos de `x`. | `p <- oak_fit_params(x, funcs$pot_025, "pot_025", 1.0, 0.1, 1e-9)` |
| `oak_transform_vec(x, params)` | Transforma `x` em torno da mediana `q2` e quartis `q1`/`q3`, mantendo não finitos como `NA_real_`. | `z <- oak_transform_vec(x, p)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajusta função nomeada ou personalizada (`"oak_manual"`) e aplica a `newdata`. | `m <- oak_manual_fit(x, func = "log1p_010", k = 1.0)`<br>`z <- oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Seleciona `func` e `k` que maximizam Shapiro–Wilk `W` (`3` a `5000` valores finitos) e transforma dados. | `m_auto <- oak_auto_fit(x)`<br>`z_auto <- oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Inverte numericamente `y` para a escala original via `stats::uniroot`. | `x_rec <- oak_inverse_transform(m_auto, z_auto)` |

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice
z_auto <- oak_auto_transform(fit_auto, x)
x_rec <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec), na.rm = TRUE)
```

### Funções em Python Explicadas e Como Chamar

> Substitua os nomes de exemplo abaixo pelos nomes reais das funções/módulo em Python quando finalizar.

| Função em Python (exemplo) | O Que Faz | Exemplo de Chamada |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Retorna dicionário das funções padrão (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). | `funcs = oak_default_funcs()` |
| `oak_compute_scale(x)` | Calcula escala a partir de amplitudes interquantílicas ou amplitude total (`1.0` como fallback). | `s = oak_compute_scale(x)` |
| `oak_fit_params(x, fn, ...)` | Calcula quantis (`q1`, `q2`, `q3`), escala e parâmetros (`k`, `c`, `eps0`). | `params = oak_fit_params(x, funcs["pot_025"], func_name="pot_025", k=1.0)` |
| `oak_transform_vec(x, params)` | Aplica transformação assimétrica ao array/série `x`, preservando `NaN`/não finitos. | `z = oak_transform_vec(x, params)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajusta função nomeada ou callable próprio e transforma `newdata`. | `m = oak_manual_fit(x, func="log1p_010", k=1.0)`<br>`z = oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Avalia funções candidatas e valores de `k`, retornando o melhor ajuste e dados transformados. | `m_auto = oak_auto_fit(x, ks=[0.5, 1.0, 2.0])`<br>`z_auto = oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol=1e-10)` | Inverte numericamente `y` de volta à escala original. | `x_rec = oak_inverse_transform(m_auto, z_auto, tol=1e-10)` |

```python
import numpy as np

# from seu_modulo_python import oak_auto_fit, oak_auto_transform, oak_inverse_transform

rng = np.random.default_rng(42)
x = rng.lognormal(mean=1.0, sigma=0.9, size=150)

m_auto = oak_auto_fit(x)
z_auto = oak_auto_transform(m_auto, x)
x_rec = oak_inverse_transform(m_auto, z_auto)
print(np.nanmax(np.abs(x - x_rec)))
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

```r
# Paquete R desde GitHub
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)
library(oaktransform)

# O cargar oak.R directamente
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

```bash
# Python (si está empaquetado) o clonar para importar localmente
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

### Funciones en R Explicadas y Cómo Llamarlas

| Función | Qué Hace | Ejemplo de Llamada |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Devuelve funciones predefinidas (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) en entradas no negativas. | `funcs <- oak_default_funcs()` |
| `oak_compute_scale(x)` | Estima escala positiva a partir de rangos intercuantílicos o amplitud total (`1.0` de respaldo). | `s <- oak_compute_scale(x)` |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Crea objeto `"oak_params"` a partir de valores numéricos finitos en `x`. | `p <- oak_fit_params(x, funcs$pot_025, "pot_025", 1.0, 0.1, 1e-9)` |
| `oak_transform_vec(x, params)` | Transforma `x` alrededor de la mediana `q2` y cuartiles `q1`/`q3`, manteniendo no finitos como `NA_real_`. | `z <- oak_transform_vec(x, p)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajusta función con nombre o personalizada (`"oak_manual"`) y aplica a `newdata`. | `m <- oak_manual_fit(x, func = "log1p_010", k = 1.0)`<br>`z <- oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Selecciona `func` y `k` que maximizan Shapiro–Wilk `W` (`3` a `5000` valores finitos) y transforma datos. | `m_auto <- oak_auto_fit(x)`<br>`z_auto <- oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Invierte numéricamente `y` hacia la escala original con `stats::uniroot`. | `x_rec <- oak_inverse_transform(m_auto, z_auto)` |

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice
z_auto <- oak_auto_transform(fit_auto, x)
x_rec <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec), na.rm = TRUE)
```

### Funciones en Python Explicadas y Cómo Llamarlas

> Sustituye los nombres de ejemplo por los nombres exactos de tus funciones/módulo en Python.

| Función en Python (ejemplo) | Qué Hace | Ejemplo de Llamada |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Devuelve diccionario de funciones predefinidas (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). | `funcs = oak_default_funcs()` |
| `oak_compute_scale(x)` | Calcula escala desde rangos intercuantílicos o amplitud total (`1.0` de respaldo). | `s = oak_compute_scale(x)` |
| `oak_fit_params(x, fn, ...)` | Calcula cuantiles (`q1`, `q2`, `q3`), escala y parámetros (`k`, `c`, `eps0`). | `params = oak_fit_params(x, funcs["pot_025"], func_name="pot_025", k=1.0)` |
| `oak_transform_vec(x, params)` | Aplica transformación asimétrica al arreglo/serie `x`, conservando `NaN`/no finitos. | `z = oak_transform_vec(x, params)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajusta función con nombre o callable propio y transforma `newdata`. | `m = oak_manual_fit(x, func="log1p_010", k=1.0)`<br>`z = oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Evalúa funciones candidatas y valores de `k`, devolviendo mejor ajuste y datos transformados. | `m_auto = oak_auto_fit(x, ks=[0.5, 1.0, 2.0])`<br>`z_auto = oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol=1e-10)` | Invierte numéricamente `y` hacia la escala original. | `x_rec = oak_inverse_transform(m_auto, z_auto, tol=1e-10)` |

```python
import numpy as np

# from tu_modulo_python import oak_auto_fit, oak_auto_transform, oak_inverse_transform

rng = np.random.default_rng(42)
x = rng.lognormal(mean=1.0, sigma=0.9, size=150)

m_auto = oak_auto_fit(x)
z_auto = oak_auto_transform(m_auto, x)
x_rec = oak_inverse_transform(m_auto, z_auto)
print(np.nanmax(np.abs(x - x_rec)))
```

---

<a id="français"></a>

## Français

`oak-transform` propose des transformations asymétriques basées sur les quantiles, un ajustement manuel ou automatique des paramètres et une inversion numérique (`stats::uniroot` sous R) pour des données continues asymétriques en **R** (`oaktransform` dans `r-pkg/`) et **Python**.

### Structure du Dépôt

```text
oak-transform/
├── r-pkg/
│   ├── DESCRIPTION
│   ├── NAMESPACE
│   └── R/
│       └── oak.R
└── python/ # à adapter selon le chemin de votre module/package Python
```

### Installation

```r
# Package R depuis GitHub
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)
library(oaktransform)

# Ou charger oak.R directement
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

```bash
# Python (si packagé) ou cloner pour un import local
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

### Fonctions R Expliquées et Comment les Appeler

| Fonction | Rôle | Exemple d'Appel |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Renvoie les fonctions intégrées (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`) sur entrées positives/nulles. | `funcs <- oak_default_funcs()` |
| `oak_compute_scale(x)` | Estime une échelle positive à partir des écarts interquantiles ou de l'étendue (`1.0` par défaut). | `s <- oak_compute_scale(x)` |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | Crée un objet `"oak_params"` à partir des valeurs finies de `x`. | `p <- oak_fit_params(x, funcs$pot_025, "pot_025", 1.0, 0.1, 1e-9)` |
| `oak_transform_vec(x, params)` | Transforme `x` autour de la médiane `q2` et des quartiles `q1`/`q3`, en gardant les non finis en `NA_real_`. | `z <- oak_transform_vec(x, p)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajuste une fonction nommée ou personnalisée (`"oak_manual"`) et l'applique à `newdata`. | `m <- oak_manual_fit(x, func = "log1p_010", k = 1.0)`<br>`z <- oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Choisit `func` et `k` maximisant `W` de Shapiro–Wilk (`3` à `5000` valeurs finies) et transforme les données. | `m_auto <- oak_auto_fit(x)`<br>`z_auto <- oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol = 1e-10)` | Inverse numériquement `y` vers l'échelle d'origine via `stats::uniroot`. | `x_rec <- oak_inverse_transform(m_auto, z_auto)` |

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice
z_auto <- oak_auto_transform(fit_auto, x)
x_rec <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec), na.rm = TRUE)
```

### Fonctions Python Expliquées et Comment les Appeler

> Remplacez les noms d'exemple ci-dessous par les noms exacts de vos fonctions/module Python.

| Fonction Python (exemple) | Rôle | Exemple d'Appel |
| :--- | :--- | :--- |
| `oak_default_funcs()` | Renvoie le dictionnaire des fonctions intégrées (`pot_025`, `pot_050`, `log1p_010`, `log1p_003`, `asinh_003`, `tanh`). | `funcs = oak_default_funcs()` |
| `oak_compute_scale(x)` | Calcule l'échelle depuis les écarts interquantiles ou l'étendue (`1.0` par défaut). | `s = oak_compute_scale(x)` |
| `oak_fit_params(x, fn, ...)` | Calcule les quantiles (`q1`, `q2`, `q3`), l'échelle et les paramètres (`k`, `c`, `eps0`). | `params = oak_fit_params(x, funcs["pot_025"], func_name="pot_025", k=1.0)` |
| `oak_transform_vec(x, params)` | Applique la transformation asymétrique au tableau/série `x`, en conservant `NaN`/non finis. | `z = oak_transform_vec(x, params)` |
| `oak_manual_fit()` / `oak_manual_transform()` | Ajuste une fonction nommée ou personnalisée et transforme `newdata`. | `m = oak_manual_fit(x, func="log1p_010", k=1.0)`<br>`z = oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | Évalue les fonctions candidates et valeurs de `k`, renvoyant le meilleur modèle et les données transformées. | `m_auto = oak_auto_fit(x, ks=[0.5, 1.0, 2.0])`<br>`z_auto = oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol=1e-10)` | Inverse numériquement `y` vers l'échelle d'origine. | `x_rec = oak_inverse_transform(m_auto, z_auto, tol=1e-10)` |

```python
import numpy as np

# from votre_module_python import oak_auto_fit, oak_auto_transform, oak_inverse_transform

rng = np.random.default_rng(42)
x = rng.lognormal(mean=1.0, sigma=0.9, size=150)

m_auto = oak_auto_fit(x)
z_auto = oak_auto_transform(m_auto, x)
x_rec = oak_inverse_transform(m_auto, z_auto)
print(np.nanmax(np.abs(x - x_rec)))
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

```r
# 从 GitHub 安装 R 包
# install.packages("remotes")
remotes::install_github(
  "Carl0000oak/oak-transform",
  ref = "main",
  subdir = "r-pkg",
  force = TRUE
)
library(oaktransform)

# 或直接加载 oak.R
source("[https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R](https://raw.githubusercontent.com/Carl0000oak/oak-transform/main/r-pkg/R/oak.R)")
```

```bash
# Python（若已打包）或克隆后本地导入
pip install "git+[https://github.com/Carl0000oak/oak-transform.git@main](https://github.com/Carl0000oak/oak-transform.git@main)"
```

### R 函数说明与调用方式

| 函数 | 功能说明 | 调用示例 |
| :--- | :--- | :--- |
| `oak_default_funcs()` | 返回非负输入上的内置变换函数（`pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh`）。 | `funcs <- oak_default_funcs()` |
| `oak_compute_scale(x)` | 基于分位数间距或极差估计正尺度（回退值为 `1.0`）。 | `s <- oak_compute_scale(x)` |
| `oak_fit_params(x, fn, func_name, k, c, eps0)` | 根据 `x` 的有限数值构建 `"oak_params"` 对象。 | `p <- oak_fit_params(x, funcs$pot_025, "pot_025", 1.0, 0.1, 1e-9)` |
| `oak_transform_vec(x, params)` | 围绕中位数 `q2` 与四分位数 `q1`/`q3` 变换 `x`，非有限值保持为 `NA_real_`。 | `z <- oak_transform_vec(x, p)` |
| `oak_manual_fit()` / `oak_manual_transform()` | 拟合指定或自定义函数（`"oak_manual"`）并变换 `newdata`。 | `m <- oak_manual_fit(x, func = "log1p_010", k = 1.0)`<br>`z <- oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | 选择使 Shapiro–Wilk `W`（`3` 至 `5000` 个有限值）最大的 `func` 与 `k` 并变换数据。 | `m_auto <- oak_auto_fit(x)`<br>`z_auto <- oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol = 1e-10)` | 使用 `stats::uniroot` 将 `y` 数值反算回原始尺度。 | `x_rec <- oak_inverse_transform(m_auto, z_auto)` |

```r
library(oaktransform)

set.seed(42)
x <- rlnorm(150, meanlog = 1.0, sdlog = 0.9)

fit_auto <- oak_auto_fit(x)
fit_auto$choice
z_auto <- oak_auto_transform(fit_auto, x)
x_rec <- oak_inverse_transform(fit_auto, z_auto)
max(abs(x - x_rec), na.rm = TRUE)
```

### Python 函数说明与调用方式

> 请将下方示例名称替换为你的 Python 模块/函数真实名称。

| Python 函数（示例） | 功能说明 | 调用示例 |
| :--- | :--- | :--- |
| `oak_default_funcs()` | 返回内置变换函数字典（`pot_025`、`pot_050`、`log1p_010`、`log1p_003`、`asinh_003`、`tanh`）。 | `funcs = oak_default_funcs()` |
| `oak_compute_scale(x)` | 根据分位数间距或极差计算尺度（回退值为 `1.0`）。 | `s = oak_compute_scale(x)` |
| `oak_fit_params(x, fn, ...)` | 计算分位数（`q1`、`q2`、`q3`）、尺度与参数（`k`、`c`、`eps0`）。 | `params = oak_fit_params(x, funcs["pot_025"], func_name="pot_025", k=1.0)` |
| `oak_transform_vec(x, params)` | 对数组/序列 `x` 应用非对称变换，保留 `NaN`/非有限值。 | `z = oak_transform_vec(x, params)` |
| `oak_manual_fit()` / `oak_manual_transform()` | 拟合命名或自定义可调用函数并变换 `newdata`。 | `m = oak_manual_fit(x, func="log1p_010", k=1.0)`<br>`z = oak_manual_transform(m, x)` |
| `oak_auto_fit()` / `oak_auto_transform()` | 评估候选函数与 `k` 值，返回最佳拟合与变换结果。 | `m_auto = oak_auto_fit(x, ks=[0.5, 1.0, 2.0])`<br>`z_auto = oak_auto_transform(m_auto, x)` |
| `oak_inverse_transform(model, y, tol=1e-10)` | 将 `y` 数值反算回原始尺度。 | `x_rec = oak_inverse_transform(m_auto, z_auto, tol=1e-10)` |

```python
import numpy as np

# from your_python_module import oak_auto_fit, oak_auto_transform, oak_inverse_transform

rng = np.random.default_rng(42)
x = rng.lognormal(mean=1.0, sigma=0.9, size=150)

m_auto = oak_auto_fit(x)
z_auto = oak_auto_transform(m_auto, x)
x_rec = oak_inverse_transform(m_auto, z_auto)
print(np.nanmax(np.abs(x - x_rec)))
```
