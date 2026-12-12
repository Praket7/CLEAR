"""Probability and paired onset diagnostics from the research implementation."""

import numpy as np
from sklearn.metrics import roc_auc_score
from .model import need


def threshold_ap(y, p, w=None):
    y = np.asarray(y, int)
    p = np.asarray(p, float)
    w = np.ones(len(y), dtype=float) if w is None else np.asarray(w, float)
    need(
        len(y) == len(p) == len(w)
        and np.isin(y, [0, 1]).all()
        and np.isfinite(p).all()
        and np.isfinite(w).all()
        and (w >= 0).all(),
        "AP inputs",
    )
    keep = w > 0
    y = y[keep]
    p = p[keep]
    w = w[keep]
    if len(y) == 0 or not np.any(y == 1) or not np.any(y == 0):
        return None
    ix = np.argsort(-p, kind="stable")
    p = p[ix]
    y = y[ix]
    w = w[ix]
    ends = np.r_[np.flatnonzero(p[:-1] != p[1:]), len(y) - 1]
    cum_pos = np.cumsum(w * y)[ends]
    cum = np.cumsum(w)[ends]
    return float(np.sum(np.diff(np.r_[0, cum_pos]) * cum_pos / cum) / cum_pos[-1])


def metric(y, p):
    y = np.asarray(y, int)
    p = np.asarray(p, float)
    if not len(y):
        return {k: None for k in ("ap", "auroc", "brier", "log_loss", "ece10")}
    bins = np.minimum((p * 10).astype(int), 9)
    q = np.clip(p, 1e-15, 1 - 1e-15)
    return {
        "ap": threshold_ap(y, p),
        "auroc": float(roc_auc_score(y, p)) if len(set(y)) == 2 else None,
        "brier": float(np.mean((p - y) ** 2)),
        "log_loss": float(-np.mean(y * np.log(q) + (1 - y) * np.log1p(-q))),
        "ece10": float(
            sum(
                np.sum(bins == k) * abs(p[bins == k].mean() - y[bins == k].mean())
                for k in range(10)
                if np.any(bins == k)
            )
            / len(y)
        ),
    }


def matched_misses(y, p, fpr):
    y = np.asarray(y, int)
    p = np.asarray(p, float)
    need(
        0 <= fpr <= 1 and np.isin(y, [0, 1]).all() and np.isfinite(p).all(),
        "matched false alert inputs",
    )
    budget = float(fpr * np.sum(y == 0))
    detected = 0.0
    for score in np.unique(p)[::-1]:
        block = y[p == score]
        neg = int(np.sum(block == 0))
        pos = int(np.sum(block == 1))
        if neg <= budget:
            budget -= neg
            detected += pos
        else:
            detected += pos * budget / neg
            break
    return float(np.sum(y == 1) - detected)


def block_weights(rng, n, block, replicates):
    need(1 <= block <= n and replicates > 0, "block length")
    return (
        rng.exponential(1.0, size=(replicates, (n + block - 1) // block))[:, np.arange(n) // block]
        + np.finfo(float).tiny
    )


def weighted_ap_matrix(y, p, w):
    """Vectorized exact weighted threshold AP, same tie handling as scalar."""
    y = np.asarray(y, int)
    p = np.asarray(p, float)
    w = np.asarray(w, float)
    need(
        w.ndim == 2
        and w.shape[1] == len(y) == len(p)
        and np.isin(y, [0, 1]).all()
        and np.unique(y).size == 2
        and np.isfinite(w).all()
        and (w > 0).all(),
        "positive bootstrap weights",
    )
    ix = np.argsort(-p, kind="stable")
    y = y[ix]
    p = p[ix]
    w = w[:, ix]
    ends = np.r_[np.flatnonzero(p[:-1] != p[1:]), len(y) - 1]
    cp = np.cumsum(w * y, axis=1)[:, ends]
    cw = np.cumsum(w, axis=1)[:, ends]
    return np.sum(np.diff(cp, axis=1, prepend=0) * cp / cw, axis=1) / cp[:, -1]


def common_support(labels, forecast, reference):
    """Report paired metrics without treating unknown outcomes as negatives."""
    y, p, b = (np.asarray(v, dtype=float) for v in (labels, forecast, reference))
    need(y.ndim == 1 and y.shape == p.shape == b.shape, "Equal one-dimensional arrays required")
    need(np.all(np.isnan(y) | np.isin(y, [0, 1])), "Labels must be binary or unknown")
    for a in (p, b):
        need(np.all(np.isnan(a) | (np.isfinite(a) & (a >= 0) & (a <= 1))), "Invalid probability")
    issued = np.isfinite(p) & np.isfinite(b)
    known = issued & np.isfinite(y)
    if issued.any():
        a, bp, t = p[issued], b[issued], y[issued]
        d0 = a * a - bp * bp
        d1 = (a - 1) ** 2 - (bp - 1) ** 2
        delta = (a - t) ** 2 - (bp - t) ** 2
        bounds = [
            float(np.mean(np.where(np.isfinite(t), delta, np.minimum(d0, d1)))),
            float(np.mean(np.where(np.isfinite(t), delta, np.maximum(d0, d1)))),
        ]
    else:
        bounds = None
    return {
        "scheduled": len(y),
        "common_issued": int(issued.sum()),
        "common_known": int(known.sum()),
        "unknown_labels": int(np.isnan(y).sum()),
        "forecast": metric(y[known], p[known]),
        "reference": metric(y[known], b[known]),
        "brier_difference_identification_bounds": bounds,
    }
