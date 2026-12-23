"""Exact synthetic counterexamples; no participant data."""
from fractions import Fraction as F
from itertools import product
import json

def evaluate():
    count = 0
    for p,s,f,d0,d1 in product((F(1,5),F(1,2),F(4,5)),(F(1,5),F(1,2),F(4,5)),(F(1,5),F(1,2),F(4,5)),(F(-2,25),F(0),F(3,25)),(F(-2,25),F(0),F(3,25))):
        r=p*s+(1-p)*f
        def cells(a,b):
            return sum(w*(v*(F(3,5)+d)+(1-v)*F(3,5)) for w,v,d in ((p,a,d1),(1-p,b,d0)))
        delta=cells(s,f)-cells(0,0)
        mix=cells(r,r)-cells(0,0)
        assert delta==p*s*d1+(1-p)*f*d0
        assert mix==r*(p*d1+(1-p)*d0)
        assert delta-mix==p*(1-p)*(s-f)*(d1-d0)
        count+=1
    return {"kind":"exact_synthetic_illustration","configurations":count,"checks":count*3}
if __name__=="__main__":
    print(json.dumps(evaluate(),sort_keys=True))
