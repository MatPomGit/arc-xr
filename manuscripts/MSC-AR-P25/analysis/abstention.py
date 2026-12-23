from fractions import Fraction as F
from itertools import product
import csv
import sys

def contrast(p, r1, r0, b, h):
    return p*r1*b - (1-p)*r0*h

def direct(p, r1, r0, b, h):
    # Shared baseline error risks: .4 when help useful, .2 otherwise.
    # With help: .4-b, .2+h. Without help: .4, .2.
    risk_a = p*(r1*F(4,10)+(1-r1)*(F(4,10)-b)) + (1-p)*(r0*F(2,10)+(1-r0)*(F(2,10)+h))
    risk_b = p*(F(4,10)-b)+(1-p)*(F(2,10)+h)
    return risk_a-risk_b

def cases():
    for p,r1,r0,b,h in product([F(2,10),F(5,10),F(8,10)], [F(1,10),F(3,10),F(5,10)], [F(1,10),F(3,10),F(5,10)], [F(1,10),F(3,10)], [F(1,10),F(3,10)]):
        v=contrast(p,r1,r0,b,h)
        assert v==direct(p,r1,r0,b,h)
        yield p,r1,r0,b,h,1-p*r1-(1-p)*r0,v

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['p','r1','r0','b','h','coverage','risk_difference'])
    out.writerows(cases())
