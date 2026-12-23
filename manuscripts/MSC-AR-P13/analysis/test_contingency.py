import unittest
from math import comb
from fractions import Fraction
from contingency import enumerate_balanced, report

class TestContingency(unittest.TestCase):
    def test_exact_counts(self):
        for n in (4, 8, 12, 16):
            row = enumerate_balanced(n)
            self.assertEqual(row["replays"], comb(n,n//2))
            self.assertEqual(row["mean_agreement"], "1/2")
            self.assertEqual(row["match_counts"],
                             {2*k:comb(n//2,k)**2 for k in range(n//2+1)})
    def test_tail(self):
        self.assertEqual(enumerate_balanced(12)["pr_agreement_at_least_075"], "37/924")
        self.assertEqual(enumerate_balanced(12)["pr_exact_match"], "1/924")
    def test_illegal(self):
        with self.assertRaises(ValueError):
            enumerate_balanced(5)
    def test_report_repeated(self):
        self.assertEqual(report(), report())

if __name__ == "__main__":
    unittest.main()
