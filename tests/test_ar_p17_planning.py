"""Synthetic Monte Carlo contract checks."""
from pathlib import Path
import sys
import json
import unittest
from collections import Counter
import numpy as np

PAPER = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P17"
sys.path.insert(0, str(PAPER / "analysis"))
try:
    # Use distinct module names to avoid collisions with other manuscripts.
    import importlib.util
    spec = importlib.util.spec_from_file_location("p17_planning", PAPER / "analysis/planning.py")
    planning = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(planning)
    from selective_risk import Decision, _rank, _estimate
finally:
    sys.path.pop(0)


class PlanningTests(unittest.TestCase):
    def test_retention(self):
        self.assertEqual(planning.retained(40), 34)
        self.assertEqual(planning.retained(120), 102)
        with self.assertRaises(ValueError):
            planning.retained(25)

    def test_vectorization_matches_reference_unequal_clusters_and_ties(self):
        rows = _rank([Decision("a", "p", .1, 0), Decision("b", "p", .2, 1),
                      Decision("c", "p", .2, 0), Decision("d", "q", .2, 1),
                      Decision("e", "q", .4, 1)])
        people = ["p", "q"]
        counts = np.array([[0, 2], [1, 1], [2, 0]])
        expected = [_estimate(rows, Counter(dict(zip(people, c)))).difference
                    for c in counts]
        np.testing.assert_array_equal(planning.contrasts(rows, people, counts), expected)

    def test_reproducibility_and_truth(self):
        args = (20, .35, .5, .08, (4, 6))
        a = planning.evaluate(*args, np.random.default_rng(42), 12, 19)
        b = planning.evaluate(*args, np.random.default_rng(42), 12, 19)
        self.assertEqual(a, b)
        self.assertAlmostEqual(a["true_population_contrast"], -.05)
        for key in ("rejection", "negative_detection", "interval_coverage"):
            self.assertTrue(0 <= a[key]["rate"] <= 1)
        self.assertLessEqual(a["mean_actual_coverage"], .8)

    def test_saved_report_contract(self):
        report = json.loads((PAPER / "results/planning.json").read_text())
        self.assertEqual(report["status"], "ASSUMPTION_CONDITIONAL_PLANNING_ONLY")
        self.assertEqual((report["seed"], report["repeats"], report["bootstrap_resamples"]),
                         (planning.SEED, planning.REPEATS, planning.RESAMPLES))
        rows = report["rows"]
        self.assertEqual(len(rows), 12)
        self.assertEqual(len({(r["recruited"], r["slope"], r["participant_spread"])
                              for r in rows}), 12)
        for row in rows:
            self.assertEqual(row["retained"], planning.retained(row["recruited"]))
            self.assertAlmostEqual(row["true_population_contrast"], -row["slope"] / 10)
            self.assertTrue(0 <= row["negative_detection"]["rate"]
                            <= row["rejection"]["rate"] <= 1)
            self.assertTrue(0 <= row["interval_coverage"]["rate"] <= 1)
            self.assertLessEqual(row["median_interval_halfwidth"],
                                 row["p90_interval_halfwidth"])

    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            planning.evaluate(20, .1, .5, .1, (4,), np.random.default_rng(1), 2, 2)


if __name__ == "__main__":
    unittest.main()
