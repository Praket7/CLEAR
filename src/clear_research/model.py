"""Frozen R35 probability combination."""

import numpy as np


def need(ok, message):
    if not ok:
        raise ValueError(message)


def blend(g1, g4, w):
    need(0 <= w <= 1, "convex weight")
    return np.where((g1 >= 0.5) == (g4 >= 0.5), w * g1 + (1 - w) * g4, g4)


def combine(g1, g4):
    """Combine equal-shaped probabilities; shared NaNs represent abstention."""
    a, b = np.asarray(g1, dtype=float), np.asarray(g4, dtype=float)
    need(
        a.shape == b.shape and np.array_equal(np.isnan(a), np.isnan(b)),
        "Common probability support required",
    )
    for p in (a, b):
        need(
            np.all(np.isnan(p) | (np.isfinite(p) & (p >= 0) & (p <= 1))),
            "Probability outside [0, 1]",
        )
    return blend(a, b, 0.75)
