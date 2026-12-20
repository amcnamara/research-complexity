"""Independent integer derivative brackets, logarithm bounds, finite calibration."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def log_range(u):
    """Rigorous ln on [1,2] by odd powers with geometric remainder."""
    assert 1 <= u <= 2
    t = (u-1)/(u+1)
    lo = 2*sum(t**i/i for i in range(1,32,2))
    return lo,lo+2*t**33/(33*(1-t*t))


D0,D1 = log_range(F(2))
def log2(u):
    assert u > 0
    r = u.numerator.bit_length()-u.denominator.bit_length()
    if u < F(2)**r:
        r -= 1
    lo,hi = log_range(u/F(2)**r)
    return r+lo/D1,r+hi/D0


def entropy(u,side):
    return -sum(t*log2(t)[1-side] for t in (u,1-u))


def derivative_positive(a,b,z):
    # Objective multiplied by 100, arguments a,b in tenths
    return 2**(8*a)*19**a > ((9+z)/z)**a * ((F(3,2)+z)/z)**(4*b)


def minimum_lower(a,b):
    lo,hi = F(0),F(1)
    for _ in range(25):
        mid = (lo+hi)/2
        if derivative_positive(a,b,mid):
            hi = mid
        else:
            lo = mid
    assert 0 < lo < hi < 1 and not derivative_positive(a,b,lo)
    assert derivative_positive(a,b,hi)
    print("minimum bracket",lo,hi)
    # Both G terms decrease, linear multiplier increases.
    def g(p):
        return entropy(p*(1-hi),0)-p*entropy(hi,1)
    return (a*g(F(1,10))+b*g(F(4,10))+a*k0*lo)/10


k0,k1 = [F(4,5)+v/10 for v in log2(F(19))]
margin = minimum_lower(4,1)+minimum_lower(6,9)-entropy(F(1,25),1)-F(3,5)*k1
assert margin > F(317,10000)
print("lower bound displayed rounded",float(margin))

def finite_test(n,k,d):
    # Assign k paired and d calibration slots in a fixed ordering.
    # Scatter the y*n zero positions uniformly, retaining exact covariance.
    for marked in range(1,n):
        y = F(marked,n)
        q = [int(i < k) for i in range(n)]
        t = [int(k <= i < k+d) for i in range(n)]
        weight = [a-F(k,d)*b for a,b in zip(q,t)]
        vals = [sum(weight[i] for i in S) for S in combinations(range(n),marked)]
        assert sum(vals)==0
        assert sum(x*x for x in vals)/len(vals) == y*(1-y)*F(n,n-1)*(k+F(k*k,d))
    # Unit shift TV of hypergeometric equals its largest atom.
    for marked in range(1,n):
        for take in range(1,n):
            row = [comb(marked,i)*comb(n-marked,take-i) for i in range(take+1)]
            assert sum(row)==comb(n,take)
            assert sum(abs(b-a) for a,b in zip([0]+row,row+[0])) == 2*max(row)
    return n-1,(n-1)**2


print("variance identities, unit shift identities",
      tuple(map(sum,zip(*(finite_test(n,n//3,1) for n in range(4,15))))))
