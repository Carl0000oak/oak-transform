oak_default_funcs <- function() {
  list(
    pot_025 = function(u) pmax(u, 0)^0.25,
    pot_050 = function(u) pmax(u, 0)^0.50,
    log1p_010 = function(u) log1p(pmax(u, 0) / 0.10),
    log1p_003 = function(u) log1p(pmax(u, 0) / 0.03),
    asinh_003 = function(u) asinh(pmax(u, 0) / 0.03),
    tanh = function(u) tanh(pmax(u, 0))
  )
}

oak_compute_scale <- function(x) {
  x <- as.numeric(x)
  x <- x[is.finite(x)]
  if (length(x) == 0L) return(1.0)
  xmin <- min(x)
  xmax <- max(x)
  if (!is.finite(xmin) || !is.finite(xmax) || xmax == xmin) return(1.0)

  q <- stats::quantile(
    x,
    probs = c(0.01, 0.05, 0.10, 0.25, 0.75, 0.90, 0.95, 0.99),
    names = FALSE,
    type = 7
  )
  candidates <- c(q[5] - q[4], q[6] - q[3], q[7] - q[2], q[8] - q[1], xmax - xmin)
  for (val in candidates) {
    if (is.finite(val) && val > 0.0) return(as.numeric(val))
  }
  1.0
}

oak_fit_params <- function(x, fn, func_name = "custom", k = 1.0, c = 0.10, eps0 = 1e-9) {
  if (!is.function(fn)) stop("'fn' deve ser uma funcao.")
  if (!is.numeric(k) || length(k) != 1L || !is.finite(k) || k <= 0) stop("'k' deve ser > 0.")
  if (!is.numeric(c) || length(c) != 1L || !is.finite(c) || c <= 0) stop("'c' deve ser > 0.")
  if (!is.numeric(eps0) || length(eps0) != 1L || !is.finite(eps0) || eps0 <= 0) stop("'eps0' deve ser > 0.")

  x <- as.numeric(x)
  x <- x[is.finite(x)]
  if (length(x) == 0L) stop("'x' precisa ter valores finitos.")

  qs <- stats::quantile(x, probs = c(0.25, 0.50, 0.75), names = FALSE, type = 7)
  q1 <- qs[1]; q2 <- qs[2]; q3 <- qs[3]
  xmin <- min(x)
  xmax <- max(x)
  s <- oak_compute_scale(x)
  eps <- eps0 * s

  structure(
    list(
      q1 = q1,
      q2 = q2,
      q3 = q3,
      scale = s,
      d32 = max(q3 - q2, eps),
      d21 = max(q2 - q1, eps),
      d_plus = max(xmax - q3, c * s) / k,
      d_minus = max(q1 - xmin, c * s) / k,
      fn = fn,
      func_name = func_name,
      k = k,
      c = c,
      eps0 = eps0
    ),
    class = "oak_params"
  )
}

oak_transform_vec <- function(x, params) {
  if (!inherits(params, "oak_params")) stop("'params' deve ser da classe 'oak_params'.")
  x_num <- as.numeric(x)
  out <- rep(NA_real_, length(x_num))
  ok <- is.finite(x_num)
  if (!any(ok)) return(out)

  xv <- x_num[ok]
  up <- pmax(xv - params$q2, 0.0)
  dn <- pmax(params$q2 - xv, 0.0)

  pos <- pmin(up / params$d32, 1.0) +
    pmax(xv - params$q3, 0.0) / params$d_plus -
    pmin(dn / params$d21, 1.0) -
    pmax(params$q1 - xv, 0.0) / params$d_minus

  out[ok] <- pos * params$fn(abs(xv - params$q2) / params$scale)
  out
}

oak_manual_fit <- function(x, func = "pot_025", k = 1.0, c = 0.10, eps0 = 1e-9, funcs = oak_default_funcs()) {
  if (is.function(func)) {
    fn <- func
    fname <- "custom"
  } else if (is.character(func) && length(func) == 1L && func %in% names(funcs)) {
    fn <- funcs[[func]]
    fname <- func
  } else {
    stop("Funcao invalida em 'func'.")
  }
  structure(list(params = oak_fit_params(x, fn, fname, k, c, eps0)), class = "oak_manual")
}

oak_manual_transform <- function(model, newdata) {
  if (!inherits(model, "oak_manual")) stop("'model' deve ser da classe 'oak_manual'.")
  oak_transform_vec(newdata, model$params)
}

oak_auto_fit <- function(x, ks = c(0.5, 1.0, 2.0), c = 0.10, eps0 = 1e-9, funcs = oak_default_funcs()) {
  x_clean <- as.numeric(x)
  x_clean <- x_clean[is.finite(x_clean)]
  if (length(x_clean) == 0L) stop("'x' precisa ter valores finitos.")

  best_score <- -Inf
  best_params <- NULL
  best_choice <- NULL

  for (fname in names(funcs)) {
    fn <- funcs[[fname]]
    for (kval in ks) {
      cand_p <- oak_fit_params(x_clean, fn, fname, kval, c, eps0)
      y <- oak_transform_vec(x_clean, cand_p)
      y_ok <- y[is.finite(y)]
      if (length(y_ok) >= 3L && length(y_ok) <= 5000L && (max(y_ok) - min(y_ok)) > 0.0) {
        w_val <- tryCatch(as.numeric(stats::shapiro.test(y_ok)$statistic), error = function(e) NA_real_)
        if (is.finite(w_val) && w_val > best_score) {
          best_score <- w_val
          best_params <- cand_p
          best_choice <- list(func = fname, k = as.numeric(kval), w_train = w_val)
        }
      }
    }
  }

  if (is.null(best_params)) {
    fname <- names(funcs)[1]
    kval <- as.numeric(ks[1])
    best_params <- oak_fit_params(x_clean, funcs[[fname]], fname, kval, c, eps0)
    best_choice <- list(func = fname, k = kval, w_train = NA_real_)
  }

  structure(list(params = best_params, choice = best_choice), class = "oak_auto")
}

oak_auto_transform <- function(model, newdata) {
  if (!inherits(model, "oak_auto")) stop("'model' deve ser da classe 'oak_auto'.")
  oak_transform_vec(newdata, model$params)
}

oak_inverse_transform <- function(model, y, tol = 1e-10) {
  params <- if (inherits(model, "oak_manual") || inherits(model, "oak_auto")) model$params else model
  if (!inherits(params, "oak_params")) stop("Objeto de modelo ou parametros invalido.")

  y_num <- as.numeric(y)
  out <- rep(NA_real_, length(y_num))
  span <- max(params$scale * 50.0, 1.0)
  base_lo <- params$q2 - span
  base_hi <- params$q2 + span

  for (i in seq_along(y_num)) {
    target <- y_num[i]
    if (!is.finite(target)) next
    lo <- base_lo
    hi <- base_hi
    while (oak_transform_vec(lo, params)[1] > target) {
      hi <- lo
      lo <- params$q2 - 2.0 * (params$q2 - lo)
    }
    while (oak_transform_vec(hi, params)[1] < target) {
      lo <- hi
      hi <- params$q2 + 2.0 * (hi - params$q2)
    }
    f_lo <- oak_transform_vec(lo, params)[1] - target
    f_hi <- oak_transform_vec(hi, params)[1] - target
    if (isTRUE(all.equal(f_lo, 0, tolerance = tol))) {
      out[i] <- lo
    } else if (isTRUE(all.equal(f_hi, 0, tolerance = tol))) {
      out[i] <- hi
    } else {
      out[i] <- stats::uniroot(
        function(z) oak_transform_vec(z, params)[1] - target,
        lower = lo,
        upper = hi,
        tol = tol
      )$root
    }
  }
  out
}
