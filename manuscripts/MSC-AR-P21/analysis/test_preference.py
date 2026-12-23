import unittest
from fractions import Fraction as F
from itertools import product
from preference import expectation

class ExactModel(unittest.TestCase):
    def test_endpoints(self):
        self.assertEqual(expectation(F(0),F(0)),0)
        self.assertEqual(expectation(F(1),F(1)),0)
    def test_neutral(self):
        for q in (F(0),F(1,2),F(1)):
            self.assertEqual(expectation(q,F(1,2)),10)
    def test_short_independent_enumeration(self):
        q,p=F(1,3),F(3,4)
        e=F(0)
        for seq in product((0,1),repeat=6):
            w=F(1)
            for i,b in enumerate(seq):
                prob=q if i<3 else p
                w*=prob if b else 1-prob
            err=sum((2*sum(seq[:i])>i)!=bool(seq[i]) for i in range(3,6))
            e+=w*err
        self.assertEqual(e,expectation(q,p,3,3))
    def test_direction(self):
        self.assertGreater(expectation(F(4,5),F(1,5)),4)
        self.assertLess(expectation(F(4,5),F(4,5)),16)
if __name__ == '__main__':
    unittest.main()
