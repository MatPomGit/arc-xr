"""Synthetic contract checks for decision-weighted selective risk."""
from pathlib import Path
import importlib.util
import itertools
import random
import unittest

PAPER = Path(__file__).resolve().parents[1] / "manuscripts/MSC-AR-P17"
spec = importlib.util.spec_from_file_location("p17_risk", PAPER / "analysis/selective_risk.py")
risk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(risk)
D = risk.Decision


class SelectiveRiskTests(unittest.TestCase):
    def test_exact_contrast_and_expected_random_comparator(self):
        rows = [D(str(i), "p", i, int(i == 4)) for i in range(5)]
        result = risk.estimate(rows)
        self.assertEqual((result.n, result.k, result.coverage), (5, 4, .8))
        self.assertEqual(result.selected_risk, 0)
        self.assertAlmostEqual(result.difference, -.2)
        random_risks = [sum(row.error for row in s) / result.k
                        for s in itertools.combinations(rows, result.k)]
        self.assertAlmostEqual(result.random_risk, sum(random_risks) / len(random_risks))

    def test_floor_and_positive_direction(self):
        result = risk.estimate([D("a", "p", 0, 1), D("b", "q", 1, 0)])
        self.assertEqual((result.n, result.k, result.coverage), (2, 1, .5))
        self.assertEqual(result.difference, .5)

    def test_ties_and_permutation(self):
        rows = [D("b", "p", .2, 1), D("a", "q", .2, 0)]
        self.assertEqual(risk.estimate(rows), risk.estimate(rows[::-1]))
        self.assertEqual(risk.estimate(rows).selected_risk, 0)

    def test_decision_weights_not_person_means(self):
        rows = [D("a", "p", 0, 0), D("b", "p", 1, 0), D("c", "p", 2, 0),
                D("d", "q", 3, 1)]
        self.assertEqual(risk.estimate(rows).random_risk, .25)
        self.assertEqual(risk.estimate(rows).difference, -.25)

    def test_bootstrap_matches_explicit_copies_and_reselection(self):
        rows = [D("a", "p", .1, 0), D("b", "p", .2, 1), D("c", "p", .2, 0),
                D("d", "q", .2, 1), D("e", "q", .4, 1)]
        seed, resamples = 123, 40
        rng = random.Random(seed)
        expected = []
        for _ in range(resamples):
            copies = []
            for copy, person in enumerate(rng.choices(["p", "q"], k=2)):
                copies.extend(D(f"{r.decision_id}:{copy}", r.person_id,
                                r.uncertainty, r.error)
                              for r in rows if r.person_id == person)
            expected.append(risk.estimate(copies).difference)
        actual = risk.bootstrap_differences(rows, resamples=resamples, seed=seed)
        self.assertEqual(actual, expected)
        self.assertEqual(actual, risk.bootstrap_differences(rows[::-1],
                                                            resamples=resamples, seed=seed))
        self.assertEqual(len(set(actual)), 3)

    def test_degenerate_interval_and_monotonic_ranking(self):
        rows = [D("a", "p", .1, 0), D("b", "q", .5, 0)]
        self.assertEqual(risk.percentile_interval(rows, resamples=20, seed=4), (0, 0))
        changed = [r._replace(uncertainty=r.uncertainty ** 2) for r in rows]
        self.assertEqual(risk.estimate(rows), risk.estimate(changed))

    def test_invalid_inputs(self):
        good = D("a", "p", 0, 0)
        for bad in [good, D("b", "", 0, 0), D("", "q", 0, 0),
                    D("b", "q", float("nan"), 0), D("b", "q", 0, 2)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                risk.estimate([good, bad])
        with self.assertRaises(ValueError):
            risk.estimate([good])
        with self.assertRaises(ValueError):
            risk.bootstrap_differences([good, D("b", "p", 1, 1)],
                                       resamples=20, seed=1)
        with self.assertRaises(ValueError):
            risk.bootstrap_differences([good, D("b", "q", 1, 0)],
                                       resamples=1, seed=1)


if __name__ == "__main__":
    unittest.main()
