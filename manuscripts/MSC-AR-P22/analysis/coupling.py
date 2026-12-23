"""Finite conditional examples of team-error bounds, not human observations."""
from fractions import Fraction as F
import json
from itertools import product

def bounds(a,b,n=20):
    return max(a,b), min(n,a+b)

def risks(a,b,n=20):
    return {F(a+b-j,n) for j in range(max(0,a+b-n),min(a,b)+1)}

def run():
    cells=[]
    for a,b in product(range(2,7),repeat=2):
        for c,d in product(range(1,a),range(1,b)):
            g,i=risks(a,b),risks(c,d)
            diffs={x-y for x in i for y in g}
            lo,hi=min(diffs),max(diffs)
            assert (lo,hi)==(F(max(c,d)-min(20,a+b),20),F(min(20,c+d)-max(a,b),20))
            cells.append({'group':[a,b],'individual':[c,d],
                          'min_delta':str(lo),'max_delta':str(hi)})
    example={'group_counts':[5,5,5], 'individual_counts':[4,4,0],
             'group_union':str(F(5,20)), 'individual_union':str(F(8,20)),
             'delta':str(F(3,20))}
    return {'status':'synthetic_exact_not_empirical','n_model_goals':20,'cells':len(cells),
            'sign_reversal_possible':sum(F(x['max_delta'])>0 for x in cells),
            'strict_improvement_guaranteed':sum(F(x['max_delta'])<0 for x in cells),
            'nonworsening_guaranteed':sum(F(x['max_delta'])<=0 for x in cells),
            'example':example,'rows':cells}
if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
