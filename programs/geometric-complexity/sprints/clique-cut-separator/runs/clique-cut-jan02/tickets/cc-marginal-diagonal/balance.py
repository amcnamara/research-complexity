"""Exact construction checks. No unknown low-rank factors enter the local readout."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def first(r):
    m, k, f = r//2, 3*r, 2*r-1
    x = [(4*r)**i for i in reversed(range(m))]
    X = sum(x)
    S = sum(t*t for t in x)
    steps = 4*k+4*X.bit_length()
    L = 2**steps
    denom = 2*f*r*(r-1)*L*L
    def value(q):
        return (f*((r-1)*(r-2)*((X*X-S)*L*L+2*q*X*L)-2*S*L*L)
                -2*((r-3)*X*L+(r-2)*q)**2)
    lo, hi = L*r*X, 4*L*r*X
    assert value(lo) > 0 > value(hi)
    for _ in range(steps):
        mid = (lo+hi)//2
        if value(mid) >= 0:
            lo = mid
        else:
            hi = mid
    assert 0 <= value(lo)*2**(2*k) < denom
    q = F(lo, L)
    c = ((r-3)*X+(r-2)*q)/f
    # Match the remaining marker-filler entry by adding marker-only masks.
    before = 0
    mass = 0
    for i, t in enumerate(x):
        tail = sum(x[i+1:])
        left = F(t*t, r-1)-t*tail
        right = t*t-2*t*tail-left
        rest = q*t-left
        assert min(left, right, rest) >= F(1, 2*(r-1))
        before += (r-3)*left+2*(r-2)*rest
        mass += 2*t*tail+left+right+2*rest
    marker = (q*c*f-before)/(r-1)
    assert marker > 1
    empty = F(value(lo), denom)
    actual = ((X+q)**2*(r-1)**2-2*S-q*q-f*c*c)/(r*(r-1))
    assert actual == mass+marker+empty
    assert (f*L*q).denominator == (f*L*c).denominator == 1
    return f*L, x, q, c


def second(p):
    m = p*p
    r, n, f, k = 2*m, 2*m+1, 4*m-1, 6*m
    u = F((r-3)*m+1, f)
    W = n+f*u
    assert W == (r-1)*m+2
    rho = F(1, k**4)
    mass = (W*W-n-f*u*u-k*(k-1)*rho)/(r*(r-1))
    s = n*(W-1-(k-1)*rho)/(r-1)
    pairs = n*(n-1)*(1-rho)
    b, c = (3*s-pairs)/4, (pairs-s)/8
    a = mass-b-c
    assert min(a, b, c) > 0
    assert 2*b+4*c == s and 2*b+12*c == pairs
    assert b*2*(r-2)+c*4*(r-4) == n*f*(u-rho)
    assert (a*r*(r-1)+b*(r-2)*(r-3)+c*(r-4)*(r-5)) == f*(f-1)*(u*u-rho)
    Q = f*k**(2*p+13)
    d = [f*(k**(i+1)+k**(j+1+p)) for i, j in product(range(p), repeat=2)]
    assert max(d)*k**12 < Q
    assert (2*k*max(d)*Q+max(d)**2)*128*k*k < rho*Q**2
    return Q, d


def instance(p):
    r, k = 2*p*p, 6*p*p
    L, x, q, c = first(r)
    Q, d = second(p)
    K = Q**2*k**12
    assert (int(K*(L*q)**2)+(Q*k)**2+31).bit_length() < (k*(k-1)//2)**2
    assert r >= 32
    # Only the test oracle knows the geometric and balanced factors.
    def factors(i):
        if i == r:
            return int(L*q), Q
        if i > r:
            return int(L*c), Q*((r-3)*(r//2)+1)//(2*r-1)
        return L*x[i//2], Q+(-1)**i*d[i//2]

    def pair(i, j):
        assert i != j
        xi, vi = factors(i)
        xj, vj = factors(j)
        return K*xi*xj + vi*vj

    contrasts = [[{4*t: 1, 4*t+1: 1, 4*t+2: -1, 4*t+3: -1} for t in range(3)],
                 [{2*t: 1, 2*t+1: -1} for t in range(3)]]
    samples = list(range(k)) if p == 4 else list(range(12))+[r-1, r, r+1, k-1]
    for i, j in combinations(samples, 2):
        for index, triple in enumerate(contrasts):
            value = readout(pair, triple, i, j)
            assert value == (K, 1)[index]*factors(i)[index]*factors(j)[index]
    return d


def readout(pair, triple, i, j):
    a, b = next((a, b) for a in triple for b in triple
                if a is not b and i not in a and j not in b)
    left = sum(sign*pair(i, l) for l, sign in a.items())
    right = sum(sign*pair(l, j) for l, sign in b.items())
    cross = sum(s*t*pair(l, n) for l, s in a.items() for n, t in b.items())
    assert cross
    return F(left*right, cross)


def splits(p, d):
    ids = list(range(p*p))
    rng = Random(537)
    balanced = []
    if p == 4:
        choices = list(combinations(range(p), p//2))
        for rows in product(choices, repeat=p):
            if all(sum(j in row for row in rows) == p//2 for j in range(p)):
                balanced.append([1 if j in rows[i] else -1 for i, j in product(range(p), repeat=2)])
        assert len(balanced) == 90 and all(not sum(a*b for a, b in zip(v, d)) for v in balanced)
    results = []
    for _ in range(40):
        H = set(rng.sample(ids, rng.randint((len(ids)+2)//3, (2*len(ids))//3)))
        rows, cols = set(range(p)), set(range(p))
        increments = []
        while rows:
            block = {i*p+j for i, j in product(rows, cols)}
            if not (H & block and block-H):
                break
            i, j = divmod(min(block & H), p)
            k, l = divmod(min(block-H), p)
            if i == k:
                k = min(rows-{i})
            if j == l:
                l = min(cols-{j})
            sq = [(i*p+j, 1), (k*p+l, 1), (i*p+l, -1), (k*p+j, -1)]
            assert not sum(sign*d[v] for v, sign in sq)
            increments.append(sum(sign*d[v] for v, sign in sq if v in H))
            rows -= {i, k}
            cols -= {j, l}
        assert 12*len(increments) >= p
        values = {sum(a*b for a, b in zip(increments, signs))
                  for signs in product((-1, 1), repeat=len(increments))}
        assert len(values) == 2**len(increments)
        if balanced:
            assert len({sum(d[i]*v[i] for i in H) for v in balanced}) >= len(values)
        results.append(len(values))
    return len(results), min(results), max(results)


if __name__ == "__main__":
    for p in (4, 6, 8, 12, 16):
        print("side, trials, min and max exhibited profiles", p, splits(p, instance(p)))
