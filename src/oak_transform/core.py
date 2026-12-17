from dataclasses import dataclass
from typing import Callable, Dict, Iterable, Optional, Tuple
import numpy as np
from scipy import optimize, stats

FuncType = Callable[[np.ndarray], np.ndarray]

DEFAULT_FUNCS: Dict[str, FuncType] = {
    "pot_025": lambda u: np.power(np.maximum(u, 0.0), 0.25),
    "pot_050": lambda u: np.power(np.maximum(u, 0.0), 0.50),
    "log1p_010": lambda u: np.log1p(np.maximum(u, 0.0) / 0.10),
    "log1p_003": lambda u: np.log1p(np.maximum(u, 0.0) / 0.03),
    "asinh_003": lambda u: np.arcsinh(np.maximum(u, 0.0) / 0.03),
    "tanh": lambda u: np.tanh(np.maximum(u, 0.0)),
}


def compute_scale(x: np.ndarray) -> float:
    arr = np.asarray(x, dtype=float)
    arr = arr[np.isfinite(arr)]
    if arr.size == 0:
        return 1.0
    xmin, xmax = float(arr.min()), float(arr.max())
    if xmax == xmin:
        return 1.0

    p10, p05, p95, p90 = np.quantile(arr, [0.10, 0.05, 0.95, 0.90])
    q1, q3 = np.quantile(arr, [0.25, 0.75])
    p01, p99 = np.quantile(arr, [0.01, 0.99])

    for val in (q3 - q1, p90 - p10, p95 - p05, p99 - p01, xmax - xmin):
        if np.isfinite(val) and float(val) > 0.0:
            return float(val)
    return 1.0


@dataclass(frozen=True)
class OAKParameters:
    q1: float
    q2: float
    q3: float
    scale: float
    d32: float
    d21: float
    d_plus: float
    d_minus: float
    func: FuncType
    func_name: str
    k: float
    c: float
    eps0: float


class _BaseOAK:
    def __init__(self, c: float = 0.10, eps0: float = 1e-9):
        if c <= 0.0 or eps0 <= 0.0:
            raise ValueError("c e eps0 devem ser maiores que zero.")
        self.c = float(c)
        self.eps0 = float(eps0)
        self.params_: Optional[OAKParameters] = None

    def _build_params(self, x: np.ndarray, fn: FuncType, func_name: str, k: float) -> OAKParameters:
        if k <= 0.0:
            raise ValueError("k deve ser maior que zero.")
        q1, q2, q3 = np.quantile(x, [0.25, 0.50, 0.75])
        xmin, xmax = float(x.min()), float(x.max())
        s = compute_scale(x)
        eps = self.eps0 * s

        return OAKParameters(
            q1=float(q1),
            q2=float(q2),
            q3=float(q3),
            scale=float(s),
            d32=max(float(q3 - q2), eps),
            d21=max(float(q2 - q1), eps),
            d_plus=max(float(xmax - q3), self.c * s) / float(k),
            d_minus=max(float(q1 - xmin), self.c * s) / float(k),
            func=fn,
            func_name=func_name,
            k=float(k),
            c=self.c,
            eps0=self.eps0,
        )

    @staticmethod
    def _apply_params(x: np.ndarray, p: OAKParameters) -> np.ndarray:
        arr = np.asarray(x, dtype=float)
        up = np.maximum(arr - p.q2, 0.0)
        dn = np.maximum(p.q2 - arr, 0.0)
        pos = (
            np.minimum(up / p.d32, 1.0)
            + np.maximum(arr - p.q3, 0.0) / p.d_plus
            - np.minimum(dn / p.d21, 1.0)
            - np.maximum(p.q1 - arr, 0.0) / p.d_minus
        )
        return pos * p.func(np.abs(arr - p.q2) / p.scale)

    def transform(self, x: np.ndarray) -> np.ndarray:
        if self.params_ is None:
            raise RuntimeError("Execute fit(x) antes de transform(x).")
        return self._apply_params(x, self.params_)

    def inverse_transform(self, y: np.ndarray, tol: float = 1e-10, maxiter: int = 100) -> np.ndarray:
        if self.params_ is None:
            raise RuntimeError("Execute fit(x) antes de inverse_transform(y).")
        p = self.params_
        y_arr = np.asarray(y, dtype=float)
        span = max(p.scale * 50.0, 1.0)
        lo, hi = p.q2 - span, p.q2 + span
        out = np.empty_like(y_arr, dtype=float)

        for idx, target in np.ndenumerate(y_arr):
            if not np.isfinite(target):
                out[idx] = np.nan
                continue
            a, b = lo, hi
            while float(self._apply_params(np.array([a]), p)[0]) > target:
                b = a
                a = p.q2 - 2.0 * (p.q2 - a)
            while float(self._apply_params(np.array([b]), p)[0]) < target:
                a = b
                b = p.q2 + 2.0 * (b - p.q2)
            out[idx] = optimize.brentq(
                lambda z: float(self._apply_params(np.array([z]), p)[0]) - target,
                a,
                b,
                xtol=tol,
                maxiter=maxiter,
            )
        return out


class OAKManual(_BaseOAK):
    def __init__(
        self,
        func: str | FuncType = "pot_025",
        k: float = 1.0,
        c: float = 0.10,
        eps0: float = 1e-9,
        funcs: Optional[Dict[str, FuncType]] = None,
    ):
        super().__init__(c=c, eps0=eps0)
        self.funcs = funcs if funcs is not None else DEFAULT_FUNCS
        self.k = float(k)
        if callable(func):
            self.func_name = getattr(func, "__name__", "custom_func")
            self._fn = func
        else:
            if func not in self.funcs:
                raise KeyError(f"Funcao '{func}' invalida. Opcoes: {list(self.funcs)}")
            self.func_name = func
            self._fn = self.funcs[func]

    def fit(self, x: np.ndarray):
        arr = np.asarray(x, dtype=float)
        arr = arr[np.isfinite(arr)]
        self.params_ = self._build_params(arr, self._fn, self.func_name, self.k)
        return self


class OAKAuto(_BaseOAK):
    def __init__(
        self,
        ks: Iterable[float] = (0.5, 1.0, 2.0),
        c: float = 0.10,
        eps0: float = 1e-9,
        funcs: Optional[Dict[str, FuncType]] = None,
    ):
        super().__init__(c=c, eps0=eps0)
        self.ks = tuple(float(v) for v in ks)
        self.funcs = funcs if funcs is not None else DEFAULT_FUNCS
        self.choice_: Optional[Tuple[str, float]] = None

    def fit(self, x: np.ndarray):
        arr = np.asarray(x, dtype=float)
        arr = arr[np.isfinite(arr)]
        best_score = -np.inf
        best_params: Optional[OAKParameters] = None
        best_choice: Optional[Tuple[str, float]] = None

        for fname, fn in self.funcs.items():
            for kval in self.ks:
                cand_p = self._build_params(arr, fn, fname, kval)
                y = self._apply_params(arr, cand_p)
                if y.size >= 3 and np.all(np.isfinite(y)) and np.ptp(y) > 0.0:
                    w = float(stats.shapiro(y[:3000])[0])
                    if np.isfinite(w) and w > best_score:
                        best_score = w
                        best_params = cand_p
                        best_choice = (fname, kval)

        if best_params is None:
            fname = next(iter(self.funcs))
            kval = self.ks[0]
            best_params = self._build_params(arr, self.funcs[fname], fname, kval)
            best_choice = (fname, kval)

        self.params_ = best_params
        self.choice_ = best_choice
        return self
