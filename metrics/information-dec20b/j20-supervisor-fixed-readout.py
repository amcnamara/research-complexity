"""Exact small-block test. Work with Gaussian integers and effects scaled by 8."""
from itertools import product
from math import prod
from fractions import Fraction

def element(s,t,i,j):
    return 2+s*t*(1-2*i) if i==j else s+1j*t*(i-j)

def test(b):
    words=list(product((0,1),repeat=b))
    alphabet=list(product((-1,1), repeat=2))
    # h/A=s*t, score s+i*t. Cross-check every physical matrix entry.
    records=[(r,prod(s+1j*t for s,t in r),sum(s*t for s,t in r)<0)
             for r in product(alphabet,repeat=b)]
    errors=[]
    for x,y in product(words,repeat=2):
        z=g=0
        for r,score,neg in records:
            a=prod(element(s,t,i,j) for (s,t),i,j in zip(r,x,y))
            g+=a*score
            z+=a*neg
        assert g==8**b*(sum(x)==0 and sum(y)==b)
        if x!=y:
            assert z==0
            continue
        exact=sum(prod(3 if i==j else 1 for i,j in zip(x,w))
                  for w in words if 2*sum(w)>b)
        assert z==2**b*exact
        decoded=exact if 0<sum(x)<b else 4**b*x[0]
        errors.append(Fraction(abs(decoded-exact),4**b))
    assert errors[0]==errors[-1]==max(errors)>0 and not any(errors[1:-1])
    print(b,len(words)**2,len(records),max(errors))
for b in (1,3,5):
    test(b)
# Averaging i^#Y times the Pauli word on |x> annihilates all but |1...1>.
for b in range(1,10):
    words=list(product((0,1),repeat=b))
    for x in words:
        assert sum((-1)**sum(1-i for i,j in zip(x,y) if j) for y in words)==2**b*(sum(x)==b)
print('Pauli columns',sum(2**b for b in range(1,10)))
