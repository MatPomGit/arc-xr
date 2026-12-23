"""Exact synthetic correction expectation; not participant or device evidence."""
from fractions import Fraction as F
import json

def expectation(q, p, warm=20, target=20):
    mass = [F(1)]
    def step(mass, prob):
        nxt = [F(0)] * (len(mass)+1)
        for k, w in enumerate(mass):
            nxt[k] += w*(1-prob)
            nxt[k+1] += w*prob
        assert sum(nxt) == 1
        return nxt
    for _ in range(warm):
        mass = step(mass, q)
    errors = F(0)
    for t in range(target):
        for k, w in enumerate(mass):
            errors += w * ((1-p) if 2*k > warm+t else p)
        mass = step(mass, p)
    return errors

def report():
    rows = []
    for q in map(F, ('0.2','0.5','0.8')):
        for p in map(F, ('0.2','0.5','0.8')):
            e = expectation(q,p)
            rows.append(dict(q=str(q),p=str(p),expected_memory=float(e),
                             expected_fixed=float(20*p),delta=float(e-20*p)))
    return dict(model="independent Bernoulli, 20 history + 20 evaluation, tie=0",
                rows=rows)
if __name__ == '__main__':
    print(json.dumps(report(),indent=2,sort_keys=True))
