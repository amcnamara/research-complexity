"""Exact controls for a deterministic advice cell. Python standard library."""
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import comb, prod


# Gaussian integers.
def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def scale(c, x):
    return c*x[0], c*x[1]


def power(x, n):
    z = (1, 0)
    while n:
        if n & 1:
            z = mul(z, x)
        x = mul(x, x)
        n //= 2
    return z


def phase(i):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[i % 4]


def mixture(m):
    a = (m-3)**m
    b = power((m-3, 3), m)[0]
    assert b < 0 < a
    p = F(a, a-b)
    assert 0 < p < 1 and p*b+(1-p)*a == 0
    return a, b


def block(m, missing, added, overlap):
    """Average the pair of conditional amplitudes on a common noisy block.
    First subset size m-missing, second size added. Split observed ones
    by their two membership flags, including the intersection.
    """
    a, b = mixture(m)
    den = 2*(a-b)*m**m*2**m
    sizes = [m-missing-overlap, added-overlap, overlap, missing-added+overlap]
    assert min(sizes) >= 0
    mass = 0
    avg = [0, 0]
    corr = [F(0), F(0)]
    z = m-3, 3
    count = 0
    for ones in product(*(range(t+1) for t in sizes)):
        wt = sum(ones)
        mult = prod(comb(t, u) for t,u in zip(sizes, ones))
        # Three joint masses for the latent sign and this specific noisy word.
        pos = a*2**m*3**wt*(m-3)**(m-wt)
        neg = a*2**m*3**(m-wt)*(m-3)**wt
        zero = -2*b*m**m
        w = pos+neg+zero
        mass += w*mult

        def numerator(k, j):
            # Latent signs +1 and -1 force the clean marked bits.
            # Under latent zero the clean bits are uniform before noise.
            base = scale(zero//(m**k), mul(power(z, k-j), power((z[0],-3), j)))
            plus, minus = scale(pos, phase(-j)), scale(neg, phase(k-j))
            h = tuple(sum(v) for v in zip(base, plus, minus))
            assert h[0]**2+h[1]**2 <= w**2
            return h

        x = numerator(m-missing, ones[0]+ones[2])
        y = numerator(added, ones[1]+ones[2])
        pair = mul(x, (y[0], -y[1]))
        for j in range(2):
            avg[j] += mult*x[j]
            corr[j] += F(mult*pair[j], den*w)
        count += 1
    assert mass == den
    k = m-missing
    exact = F(a*power(z,k)[0]-b*(m-3)**k, (a-b)*m**k)
    assert [F(v, den) for v in avg] == [exact, F(0)]
    assert corr[1] == 0
    assert abs(corr[0]) <= min(1, F(6*(missing+added),m))
    if missing == added == 0:
        assert exact == corr[0] == 0
    return count, corr[0]


def advice_cell():
    # Arbitrary dense advice cell on eight buckets. Exact distances
    # by multi-source breadth first search; all cyclic relabelings.
    s, L = 8, 3
    words = list(product(range(L), repeat=s))
    cell = {u for u in words if u[0] != 2 and sum(u)%3 == 0}
    nearest = {u:u for u in cell}
    distance = dict.fromkeys(cell, 0)
    queue = deque(sorted(cell))
    while queue:
        u = queue.popleft()
        for i in range(s):
            for z in range(L):
                v = u[:i]+(z,)+u[i+1:]
                if v not in nearest:
                    nearest[v] = nearest[u]
                    distance[v] = distance[u]+1
                    queue.append(v)
    def dist(x, y):
        return sum(a != b for a,b in zip(x,y))
    assert all(dist(u,nearest[u]) == distance[u] for u in words)
    codes = list(product(range(L), repeat=s//2))
    totals, best = 0, []
    for offset in words:
        close = []
        for c in codes:
            target = tuple((c[i//2]+offset[i])%L for i in range(s))
            if distance[target] <= 1:
                close.append((c,target))
        totals += len(close)
        if len(close) > len(best):
            best = close
    assert totals == sum(v <= 1 for v in distance.values())*len(codes)
    packed = []
    for c,t in best:
        if all(dist(c,v) >= 2 for v,u in packed):
            packed.append((c,t))
    assert len({nearest[t] for c,t in packed}) == len(packed)
    assert len(packed)*(1+4*(L-1)) >= len(best)
    return len(cell), len(words), totals, len(best), len(packed)


if __name__ == "__main__":
    for m in range(12, 513):
        mixture(m)
    print("mixtures", 501)
    samples = [block(m, u, v, w) for m in [12, 16, 32, 64]
               for u,v,w in [(0,0,0), (1,0,0), (0,1,1), (1,1,0), (1,1,1)]]
    print("posterior classes", sum(t for t,v in samples),
          "nonzero correlations", sum(v != 0 for t,v in samples))
    print("cell, words, close, best, packed", advice_cell())
