import unittest
from fractions import Fraction as F
from coupling import risks, run

class CouplingTest(unittest.TestCase):
    def test_exact_bounds(self):
        for a in range(21):
            for b in range(21):
                r=risks(a,b)
                self.assertEqual(min(r),F(max(a,b),20))
                self.assertEqual(max(r),F(min(20,a+b),20))
    def test_counterexample(self):
        r=run()
        self.assertEqual(r['cells'],225)
        self.assertEqual(r['sign_reversal_possible'],50)
        self.assertEqual(r['strict_improvement_guaranteed'],120)
        self.assertEqual(r['nonworsening_guaranteed'],175)
        self.assertEqual(F(r['example']['delta']),F(3,20))
if __name__=='__main__': unittest.main()
