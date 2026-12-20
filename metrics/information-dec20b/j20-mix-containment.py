"""Exact integer counts for rare sections, including both endpoint ties."""
from math import comb, isqrt, sqrt, pi, exp
from fractions import Fraction as F
from collections import Counter
from itertools import product


def kind(x, y, n, k):
    # Determine |x + y/(k sqrt n)| <= 1 with y >= 0 after symmetry.
    if y < 0:
        x, y = -x, -y
    return x <= 1 and y*y <= (1-x)**2*k*k*n and (x >= -1 or y*y >= (1+x)**2*k*k*n)


def strip(s, n, k):
    # k <= s/sqrt(n) <= k+1/sqrt(k); use nonnegative s.
    v = k*s*s-(k**3+1)*n
    return s >= 0 and s*s >= k*k*n and (v <= 0 or v*v <= 4*k**3*n*n)


def counts(m):
    k = m.bit_length()-1
    d = 4*k
    n = m-d
    assert n > k*k and n % 2 == 0
    # For fixed y >= 0, x=0 contributes below the first threshold.
    # At each odd threshold both adjacent even x's contribute.
    multiplicity = {2*i-d: comb(d, i) for i in range(d+1)}
    pop = Counter()
    atom = comb(n, n//2)
    direct_strip = tie = total = 0
    for y in range(0, n+1, 2):
        mass = atom*(1 if not y else 2)
        total += mass
        q = isqrt(y*y//(k*k*n))
        candidates = [-j for j in (q-1, q, q+1) if j >= 0 and j%2 == 0]
        for x in candidates:
            if x in multiplicity and kind(x, y, n, k):
                pop[abs(x)] += mass*multiplicity[x]
        if strip(y, n, k):
            assert kind(-2, y, n, k)
            direct_strip += mass*multiplicity[2]
        if y*y == n*k*k:
            tie += mass
            assert kind(0, y, n, k) and kind(-2, y, n, k)
        if n <= 500:
            assert sorted(x for x in candidates if x in multiplicity and kind(x,y,n,k)) == [
                x for x in multiplicity if kind(x,y,n,k)]
        atom = atom*((n-y)//2)//((n+y)//2+1)
    assert total == 2**n
    g = multiplicity[0]*total
    f = pop.total()
    assert direct_strip <= pop[2] <= f-pop[0]
    tv = 1-F(pop[0], max(f,g))
    assert tv == max(1-F(pop[0], f), 1-F(pop[0], g))
    # A contaminating point at all positive weak products outweighs
    # the entire central part after multiplying by exp(S).
    if n > k*isqrt(n)+1+2*k*k:
        assert (n-2*k*k)**2 > k*k*n
    scale = sqrt(2/pi)*exp(-k*k/2)/k
    print(m, k, int(tie > 0), round(float(tv)/scale, 6),
          round(float(F(direct_strip, f))/scale, 6))
    return int(tie>0)


def cells():
    count = 0
    for p, q, x, y in product(range(9), repeat=4):
        # A restricted target cell and an unrestricted simulator cell.
        assert min(p*x,q*y) <= (p+q)*min(x,y)
        count += 1
    return count


if __name__ == "__main__":
    print("m k tie TV/scale strip/scale (rounded)")
    ms = sorted({2**k for k in range(6, 15)} |
                {s*s+4*k for s in range(10, 121, 10) for k in range(6, 15)
                 if (s*s+4*k).bit_length()-1 == k})
    print("lengths",len(ms),"ties",sum(map(counts, ms)),"cells", cells())
