"""Geographic nearest-reference diagnostic (kilometers)."""

import numpy as np


def nearest_geo(coords, ref, refmask):
    a = np.radians(coords)
    b = np.radians(ref)
    h = (
        np.sin((a[:, None, 0] - b[None, :, 0]) / 2) ** 2
        + np.cos(a[:, None, 0])
        * np.cos(b[None, :, 0])
        * np.sin((a[:, None, 1] - b[None, :, 1]) / 2) ** 2
    )
    d = 6371.0088 * 2 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))
    d[np.flatnonzero(refmask), np.arange(len(ref))] = np.inf
    return d.min(axis=1)
