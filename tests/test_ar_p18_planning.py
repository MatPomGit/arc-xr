"""MSC-AR-P18 estimator and conditional-planning regression."""
from pathlib import Path
import importlib.util
import json
import unittest
import numpy as np

PAPER = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P18"
spec = importlib.util.spec_from_file_location("p18_planning", PAPER / "analysis/planning.py")
planning = importlib.util.module_from_spec(spec)
spec.loader.exec_module(planning)


class P18PlanningTest(unittest.TestCase):
    def test_equal_increases_cancel(self):
        self.assertAlmostEqual(float(planning.contrast([8, 4, 10, 6], 12)), 0)

    def test_direction(self):
        self.assertAlmostEqual(float(planning.contrast([8, 4, 9, 3], 12)), 1/6)

    def test_conservative_balanced_retention(self):
        self.assertEqual(planning.retained(20), 16)
        self.assertEqual(planning.retained(80), 68)
        with self.assertRaises(ValueError):
            planning.retained(25)

    def test_small_replay_is_deterministic(self):
        first = planning.evaluate(20, .1, .05, np.random.default_rng(42), 30, 99)
        second = planning.evaluate(20, .1, .05, np.random.default_rng(42), 30, 99)
        self.assertEqual(first, second)
        self.assertTrue(0 <= first["studentized_coverage"] <= 1)

    def test_report_shape(self):
        report = json.loads((PAPER / "results/planning.json").read_text())
        self.assertEqual(report["status"], "ASSUMPTION_CONDITIONAL_PLANNING_ONLY")
        rows = report["rows"]
        self.assertEqual(len(rows), 24)
        self.assertEqual(len({(r["recruited"], r["assumed_effect"],
                               r["individual_effect_halfwidth"]) for r in rows}), 24)
        self.assertTrue(all(0 <= r["studentized_positive_detection_rate"] <= 1 for r in rows))


if __name__ == "__main__":
    unittest.main()
