"""Post-hoc analytical benchmark checks; frozen simulation remains untouched."""
import importlib.util
import json
import math
from pathlib import Path
import unittest

ANALYSIS = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P25/analysis"
spec = importlib.util.spec_from_file_location("gaze_expected", ANALYSIS / "gaze_expected.py")
expected = importlib.util.module_from_spec(spec)
spec.loader.exec_module(expected)


class ExpectedLossTests(unittest.TestCase):
    def test_exact_cost_boundaries(self):
        self.assertEqual(expected.cost_factor(.2, 1), 0)
        self.assertEqual(expected.cost_factor(.5, .25), 0)
        self.assertLess(expected.cost_factor(.2, .25), 0)
        self.assertTrue(all(expected.cost_factor(p, 4) > 0 for p in (.2, .5, .8)))

    def test_unavailability_and_symmetry(self):
        self.assertEqual(expected.unavailable(.08, 0, 1), 1)
        self.assertAlmostEqual(expected.unavailable(.16, -.1, .2), expected.unavailable(.16, .1, .2), places=13)
        self.assertGreater(expected.unavailable(.08, 0, .2), .2)

    def test_uniform_position_integral_against_quadrature(self):
        # Independent Simpson quadrature of the normal-tail probabilities.
        n = 1024
        s = 0.0
        for t in range(1, 21):
            for m in (.75, 1.25):
                for k in range(2):
                    lo, hi = (k + .2) / 2, (k + .8) / 2
                    def f(x):
                        z = x + .1 * t / 20
                        scale = .16 * m * math.sqrt(2)
                        return .5 * (math.erfc(z / scale) + math.erfc((1 - z) / scale))
                    s += (f(lo) + f(hi) + sum((4 if j % 2 else 2) * f(lo + (hi - lo) * j / n) for j in range(1, n))) / (3 * n)
        self.assertAlmostEqual(expected.unavailable(.16, .1, .2), .2 + .8 * s / 80, places=10)

    def test_frozen_grid(self):
        report = json.loads((ANALYSIS / "gaze_final.json").read_text())
        result = expected.check(report)
        self.assertEqual(result["primary_cells"], 54)
        for weight, counts in (("0.25", [18, 18, 18]), ("1.0", [0, 18, 36]), ("4.0", [0, 0, 54])):
            self.assertEqual(result["summary"][weight]["expected_negative_zero_positive"], counts)
        self.assertAlmostEqual(result["nominal"]["u"], .21269390086497544, places=12)
        self.assertAlmostEqual(result["nominal"]["contrasts"]["1.0"]["expected"], .06380817025949263, places=12)
        self.assertEqual(result["nominal"]["contrasts"]["0.25"]["expected"], 0)

if __name__ == "__main__":
    unittest.main()
