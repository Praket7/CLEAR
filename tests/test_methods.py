import unittest
from datetime import datetime, timezone
import numpy as np
from clear_research.model import combine
from clear_research.metrics import (
    common_support,
    threshold_ap,
    matched_misses,
    block_weights,
    weighted_ap_matrix,
)
from clear_research.geography import nearest_geo
from clear_research.calendar import required_sources


class ResearchMethods(unittest.TestCase):
    def test_blend_preserves_g4_decision(self):
        p = np.linspace(0, 1, 101)
        a, b = np.meshgrid(p, p)
        np.testing.assert_array_equal(combine(a, b) >= 0.5, b >= 0.5)

    def test_blend_and_abstention(self):
        np.testing.assert_allclose(
            combine([0.1, 0.8, 0.8, np.nan], [0.2, 0.9, 0.4, np.nan]),
            [0.125, 0.825, 0.4, np.nan],
            equal_nan=True,
        )
        with self.assertRaises(ValueError):
            combine([0.2], [np.nan])
        with self.assertRaises(ValueError):
            combine([1.01], [0.2])

    def test_tied_average_precision(self):
        self.assertAlmostEqual(threshold_ap([1, 0, 1], [0.8, 0.8, 0.4]), 7 / 12)
        self.assertIsNone(threshold_ap([0, 0], [0.1, 0.2]))

    def test_unknown_labels_and_bounds(self):
        r = common_support([0, 1, np.nan], [0.1, 0.9, 0.8], [0.2, 0.7, 0.3])
        self.assertEqual(r["common_known"], 2)
        self.assertEqual(r["common_issued"], 3)
        self.assertAlmostEqual(r["forecast"]["brier"], 0.01)
        lo, hi = r["brier_difference_identification_bounds"]
        self.assertLess(lo, hi)
        for y in (0, 1):
            delta = (
                (0.1**2 - 0.2**2)
                + (0.9 - 1) ** 2
                - (0.7 - 1) ** 2
                + (0.8 - y) ** 2
                - (0.3 - y) ** 2
            ) / 3
            self.assertLessEqual(lo - 1e-15, delta)
            self.assertLessEqual(delta, hi + 1e-15)

    def test_matched_false_alert_ties(self):
        self.assertAlmostEqual(matched_misses([1, 0, 1, 0], [0.9, 0.9, 0.5, 0.1], 0.25), 1.5)

    def test_crossed_temporal_weight_shape(self):
        w = block_weights(np.random.default_rng(7), 52, 4, 20)
        self.assertEqual(w.shape, (20, 52))
        np.testing.assert_array_equal(w[:, 0], w[:, 3])
        self.assertTrue(np.all(w > 0))

    def test_weighted_ap(self):
        w = np.array([[1.0, 1.0, 1.0], [1.0, 2.0, 3.0]])
        a = weighted_ap_matrix([1, 0, 1], [0.8, 0.8, 0.4], w)
        np.testing.assert_allclose(a, [threshold_ap([1, 0, 1], [0.8, 0.8, 0.4], x) for x in w])

    def test_geographic_self_exclusion(self):
        q = np.array([[0.0, 0.0], [0.0, 1.0], [0.0, 2.0]])
        np.testing.assert_allclose(
            nearest_geo(q, q[:2], np.array([True, True, False])), 111.19508, atol=0.001
        )

    def test_calendar(self):
        daily, weather = required_sources(datetime(2027, 4, 4, tzinfo=timezone.utc))
        self.assertEqual((len(daily), len(weather)), (380, 112))
        self.assertEqual(daily[-1], "2027-04-02")
        self.assertEqual(weather[0], ("2027-04-04T00:00:00+00:00", 30))
        self.assertEqual(weather[-1][1], 192)
        with self.assertRaises(ValueError):
            required_sources(datetime(2027, 4, 5, tzinfo=timezone.utc))


if __name__ == "__main__":
    unittest.main()
