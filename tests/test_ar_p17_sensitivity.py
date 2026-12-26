"""Contract checks for the independent P17 sensitivity checkpoint."""
from pathlib import Path
import importlib.util
import json
import sys
import unittest

PAPER = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P17"
sys.path.insert(0, str(PAPER / "analysis"))
try:
    spec = importlib.util.spec_from_file_location("p17_sensitivity", PAPER / "analysis/sensitivity.py")
    sensitivity = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sensitivity)
finally:
    sys.path.pop(0)


class SensitivityTests(unittest.TestCase):
    def test_wilson_endpoints(self):
        lo, hi = sensitivity.wilson(0, 1000)
        self.assertAlmostEqual(lo, 0)
        self.assertGreater(hi, 0)
        lo, hi = sensitivity.wilson(1000, 1000)
        self.assertLess(lo, 1)
        self.assertAlmostEqual(hi, 1)

    def test_pooled_counts(self):
        keys = ("rejection", "negative_detection", "interval_coverage")
        batches = [{k: {"rate": p} for k in keys} for p in (.8, .9)]
        summary = sensitivity.combine(batches, 500)
        self.assertEqual(summary["negative_detection"]["count"], 850)
        self.assertEqual(summary["negative_detection"]["rate"], .85)
        self.assertEqual(summary["negative_detection"]["batch_rates"], [.8, .9])

    def test_deterministic_small_run(self):
        self.assertEqual(sensitivity.run(2, 5), sensitivity.run(2, 5))

    def test_report_contract(self):
        report = json.loads((PAPER / "results/sensitivity.json").read_text())
        self.assertEqual(report["status"], "ASSUMPTION_CONDITIONAL_SENSITIVITY_ONLY")
        self.assertEqual(report["seed"], sensitivity.SEED)
        self.assertEqual(report["batches"], sensitivity.BATCHES)
        self.assertEqual(report["repeats_per_batch"], sensitivity.BATCH_REPEATS)
        self.assertEqual(report["bootstrap_resamples"], sensitivity.RESAMPLES)
        rows = report["rows"]
        self.assertEqual(len(rows), 9)
        self.assertEqual(len({(r["scenario"], r["recruited"], r["slope"]) for r in rows}), 9)
        for row in rows:
            self.assertEqual(len(row["batch_details"]), sensitivity.BATCHES)
            self.assertEqual(row["summary"],
                             sensitivity.combine(row["batch_details"], sensitivity.BATCH_REPEATS))
            self.assertAlmostEqual(row["true_population_contrast"], -row["slope"]/10)
            for x in row["summary"].values():
                self.assertLessEqual(x["mc95_wilson"][0], x["rate"] + 1e-14)
                self.assertGreaterEqual(x["mc95_wilson"][1], x["rate"] - 1e-14)


if __name__ == "__main__":
    unittest.main()
