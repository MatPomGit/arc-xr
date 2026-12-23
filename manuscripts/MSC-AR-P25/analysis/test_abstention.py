import unittest
from fractions import Fraction as F
from abstention import contrast,cases

class TestModel(unittest.TestCase):
    def test_grid(self):
        rows=list(cases())
        self.assertEqual(len(rows),108)
        self.assertEqual([sum(row[-1]<0 for row in rows),sum(row[-1]>0 for row in rows),sum(row[-1]==0 for row in rows)],[50,50,8])
    def test_equal_coverage(self):
        p,b,h=F(1,2),F(3,10),F(3,10)
        self.assertEqual(contrast(p,F(1,10),F(5,10),b,h),-F(6,100))
        self.assertEqual(contrast(p,F(5,10),F(1,10),b,h),F(6,100))
    def test_no_rejection(self):
        self.assertEqual(contrast(F(1,2),0,0,F(3,10),F(3,10)),0)
if __name__=='__main__': unittest.main()
