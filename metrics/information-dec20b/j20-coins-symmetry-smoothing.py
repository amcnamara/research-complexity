"""Small controls for random-order exposure, moments, lattice shifts."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, pi, sqrt


def ahead(l):
    # Each full letter is a class bit and a tag. All future class bits
    # are known from first-half tags in the lexicographic order.
    n = 2*l
    fixed = set()
    for i in range(n):
        assert i < l or i-l in fixed
        fixed.add(i)
    count = 0
    for j in range(l//2+1):
        for prefix in combinations(range(n),j):
            known = {i%l for i in prefix}
            # Current class is fair only at an unexposed second occurrence.
            free = [i for i in range(l,n) if i-l not in known]
            assert len(free) >= l-j
            assert F(len(free), n-j) >= F(1,4)
            assert 2**(l-len(known)) >= 2**(l-j)
            count += 1
    return count


def moment(l):
    n = 2*l
    # Frequency t on the product of class and input bits. Use fair input
    # conditioned on a global congruence.
    X = [x for x in product(range(2),repeat=n) if sum(x)%3 == 0]
    count = 0
    for m in range(2,33):
        t = 2*pi/m
        d2 = abs(1-exp(1j*t))**2
        k = ceil(1/d2)
        h = sum(F(comb(2*k,j),4**k)*abs((1+exp(1j*t*(j-k)))/2)
                for j in range(2*k+1))
        second = sum(F(comb(2*k,j),4**k)*abs((1+exp(1j*t*(j-k)))/2)**2
                     for j in range(2*k+1))
        assert abs(second - (1+(1-d2/4)**k)/2) < 1e-11
        assert h**2 <= second + 1e-12
        # E over the tag bits first. Each x contributes a factor for
        # every one in the last l positions.
        raw = abs(sum(((1+exp(1j*t))/2)**sum(x[l:]) for x in X)/len(X))
        upper = (2**n/len(X)*h**l)**(1/(2*k))
        assert raw <= upper + 1e-11
        count += 1
    return count


def lattice(n):
    # Independent fair signs on both sides give a Bin(n,1/4) count.
    # Compare exact lattice TV after a unit shift and biased residues.
    p = [F(comb(n,j)*3**(n-j),4**n) for j in range(n+1)]
    assert sum(p) == 1
    shifted = sum(abs(x-y) for x,y in zip(p+[0],[0]+p))/2
    assert shifted == max(p) and shifted*sqrt(n) <= 1
    out = []
    for m in (max(2,int(n**.25)), round(2*sqrt(n))):
        err = sum(abs(sum(p[j::m])-F(1,m)) for j in range(m))/2
        out.append(float(err))
    return out


if __name__ == "__main__":
    print("prefix sets",sum(ahead(l) for l in range(2,10)))
    print("moments",sum(moment(l) for l in range(2,7)))
    print("residue TV", [lattice(n) for n in (16,64,256,1024)])
