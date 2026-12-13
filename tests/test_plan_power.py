"""Regression tests for the planning sensitivity calculation."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from plan_power import minimum_n, power, retained


class PowerPlanningTests(unittest.TestCase):
    def test_reference_grid_and_minimality(self):
        for effect, paired, parallel in ((.3, 120, 420), (.4, 80, 240), (.5, 40, 160)):
            for design, expected in (("paired", paired), ("parallel", parallel)):
                with self.subTest(effect=effect, design=design):
                    n = minimum_n(effect, design)
                    self.assertEqual(n, expected)
                    self.assertGreaterEqual(power(n, effect, design), .8)
                    self.assertLess(power(n - 20, effect, design), .8)

    def test_balanced_retention_and_sequence_step(self):
        self.assertEqual(retained(420, .15, "parallel"), 356)
        self.assertEqual(retained(120, .15, "paired"), 102)
        self.assertEqual(minimum_n(.4, "paired", step=60) % 60, 0)

    def test_invalid_inputs(self):
        for fn, args in ((retained, (21, .15, "parallel")),
                         (retained, (20, 1, "paired")),
                         (power, (20, 0, "paired")),
                         (power, (20, .5, "invalid"))):
            with self.subTest(fn=fn, args=args), self.assertRaises(ValueError):
                fn(*args)
        with self.assertRaises(ValueError):
            minimum_n(.3, "paired", step=10)
        with self.assertRaises(ValueError):
            minimum_n(.3, "parallel", max_n=20)

    def test_monotonic_power(self):
        for design in ("paired", "parallel"):
            self.assertGreater(power(100, .4, design), power(80, .4, design))
            self.assertLess(power(100, .4, design), power(100, .5, design))
            self.assertLess(power(100, .4, design, attrition=.2),
                            power(100, .4, design, attrition=0))


if __name__ == "__main__":
    unittest.main()
