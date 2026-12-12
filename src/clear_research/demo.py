"""A reproducible example using invented probabilities and labels."""

import json
import numpy as np
from .model import combine
from .metrics import common_support


def main():
    g1 = np.array([0.1, 0.8, 0.6, 0.2, np.nan, 0.4])
    g4 = np.array([0.2, 0.7, 0.4, 0.3, np.nan, 0.6])
    labels = np.array([0, 1, 1, 0, np.nan, np.nan])
    print(
        json.dumps(
            {"fictional": True, "comparison": common_support(labels, combine(g1, g4), g4)},
            indent=2,
            allow_nan=False,
        )
    )


if __name__ == "__main__":
    main()
