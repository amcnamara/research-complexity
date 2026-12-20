"""Exact tests for three-word omissions. No optimizer or sampling."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb

letters = tuple(product([-1, 1], repeat=2))


def terms(word, omitted):
    bad = 0
    affine = []
    for (x, y), (a, b) in zip(word, omitted):
        d = (1+a*x)*(1+b*y)//4
        ell = -a*b*(1+a*x+b*y)
        assert d == ((x,y) == (a,b)) and x*y-ell == 4*a*b*d
        bad += d
        affine.append(ell)
    return bad, affine


def sizes(r):
    count = sum(comb(r,j)**2 * 4**(r-j) for j in range(r+1))
    target = 4**r * comb(2*r,r)
    assert target * 9**r <= count * 16**r
    return count,target


for r in range(1, 129):
    sizes(r)
trials = 0
for r in range(1, 5):
    m = 2*r
    omit = ((1,1),)*r+((1,-1),)*r
    losses = Counter()
    layer = 0
    for word in product(letters, repeat=m):
        trials += 1
        bad, affine = terms(word, omit)
        loss = bad + sum(affine)**2
        valid = sum(x*y for x,y in word) == 0
        assert (loss == 0) == (valid and all(x != y for x,y in zip(word,omit)))
        losses[loss] += 1
        layer += valid
    assert (losses[0],layer) == sizes(r)
    # e^(-beta) = 1/(16*4^m). Sum all positive exponent terms exactly.
    leakage = sum(v*F(1,16*4**m)**j for j,v in losses.items() if j)
    assert leakage/(losses[0]+leakage) <= F(1,16)
    print(m, "pairs: target",layer,"face",losses[0],"paired",6**r)
assert sizes(3)[0] == 245 > 6**3


def background(w):
    # An inhomogeneous quadratic with signed cross-site terms.
    k = sum((x+y) + x*y for x,y in w)
    k += sum((2*i+1)*w[i][0]*w[i+1][1] for i in range(len(w)-1))
    return F(2)**k


def check_reverse(coeff, threshold):
    m = len(coeff)
    target = {}
    for w in product(letters, repeat=m):
        if sum(c*x*y for (x,y),c in zip(w,coeff)) + w[0][0] == threshold:
            target[w] = background(w)
    total = sum(target.values())
    assert total
    target = {w:z/total for w,z in target.items()}
    pi = F(0)
    reverse = defaultdict(F)
    chi = F(0)
    used = 0
    for u in product(letters,repeat=m):
        allowed = {}
        for w, mass in target.items():
            bad, affine = terms(w,u)
            if bad == 0:
                assert sum(c*t for c,t in zip(coeff,affine)) + w[0][0] == threshold
                allowed[w] = mass
        z = sum(allowed.values())
        if z == 0:
            continue
        used += 1
        prob = z/3**m
        pi += prob
        for w, val in allowed.items():
            q = val/z
            reverse[w] += prob*q
            chi += prob*q*q/target[w]
    assert pi == 1 and reverse == target
    assert chi == F(used,3**m) <= F(4,3)**m
    print("weighted level",threshold,"words",len(target),"used",used,"second moment",chi)


check_reverse([1,1,1,1], 1)
check_reverse([1,2,-3,5], 4)
check_reverse([1,2,-3,5], 12)
print("support checks",trials,"collision checks",128)
