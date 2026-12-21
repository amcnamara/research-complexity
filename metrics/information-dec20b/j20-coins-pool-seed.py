"""Exact checks for the seed menu and the conditional large-pool comparison."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def moments(counts, letters):
    total = F(0)
    for k,x in enumerate(counts,1):
        for s in combinations(range(4), k):
            if all(a in s for a in letters):
                total += F(x,112*comb(4,k)*k**len(letters))
    return total


for k in range(5):
    terms = [moments((4,0,108,0), w)-moments((0,48,0,64), w)
             for w in product(range(3), repeat=k)]
    if k < 4:
        assert not any(terms)
    else:
        assert any(terms)
print("121 single-site coefficients, first mismatch in order four")

for l in range(1,201):
    b = [F(comb(l,i),2**l) for i in range(l+1)]
    diff = [x-y for x,y in zip([F(0)]+b,b+[F(0)])]
    ref = [F(comb(l+1,i),2**(l+1)) for i in range(l+2)]
    assert sum(abs(x) for x in diff)**2 <= sum(x*x/y for x,y in zip(diff,ref)) == F(4,l+1)
print("200 fair-binomial norms")

# Simultaneous trimming of all six possible observed pools for three
# single-bipartition schedules on five sites. Tally for each seed separately.
n, L = 5, 2
all_sites = (1<<n)-1
cases = 0
for menu in product(range(1<<n), repeat=3):
    active = all_sites
    for mask in menu:
        for r in (mask,all_sites-mask):
            if r.bit_count() < L:
                active &= all_sites-r
    for mask in menu:
        sizes = [(mask if mask>>i & 1 else all_sites-mask).bit_count()
                 for i in range(n) if active>>i & 1]
        assert all(s >= L for s in sizes)
        assert sum(F(1,s*s) for s in sizes) <= F(2,L)
        cases += 1
print("conditional seed tallies", cases)

assert F(61,64)**48 < F(1,8)
assert F(1,8) + F(1,6) < F(1,3)
assert 2*64*F(1,6)**2 > 1
print("menu tail constants pass")
