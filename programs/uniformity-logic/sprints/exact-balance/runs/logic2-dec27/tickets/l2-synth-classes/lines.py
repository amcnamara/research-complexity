"""Exact counts for the adverse sample. No source-table lookup is used."""
from itertools import combinations
from math import comb


def times(a, b, q):
    # Polynomial basis for the small affine planes used below.
    modulus = {2: 3, 4: 7, 8: 11, 16: 19}[q]
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a >= q:
            a ^= modulus
    return z


def incidence(q):
    for i in range(1, q):
        assert {times(i, j, q) for j in range(q)} == set(range(q))
    subsets = []
    for direction in range(q+1):
        for intercept in range(q):
            L = set()
            for x in range(q):
                for y in range(q):
                    t = x if direction == q else y ^ times(direction, x, q)
                    if t == intercept:
                        L.add(q*x+y)
            assert len(L) == q
            subsets.append(L)
    assert len(set(map(frozenset, subsets))) == q*(q+1)
    for j, L in enumerate(subsets):
        assert not L & subsets[j ^ 1]
        # On flag zero accept L, on flag one accept the complement of its mate.
        assert len(L)+q*q-len(subsets[j ^ 1]) == q*q
    return subsets


def geometry():
    samples = plane_pairs = 0
    for q in (2, 4, 8):
        lines = incidence(q)
        for a, v in ((a, v) for a in range(q*q) for v in range(q*q)):
            # All q times of a random affine parametrization in the plane.
            pts = {a ^ (q*times(i, v//q, q) + times(i, v % q, q)) for i in range(q)}
            j = next(j for j, L in enumerate(lines) if pts <= L)
            assert pts.isdisjoint(lines[j ^ 1])
            samples += 1
        for j, k in combinations(range(q), 2):
            seen = {(a ^ times(j, v, q), a ^ times(k, v, q))
                    for a in range(q) for v in range(q)}
            assert len(seen) == q*q
            plane_pairs += 1
    return samples, plane_pairs


def correction(k, q, s):
    M = 1 << s
    den = (1 << k)*q*q
    weights = []
    for f in range(1 << k):
        w = q*q
        for S in range(1 << k):
            d = S.bit_count()
            if d >= 4 and not d % 2:
                w -= 2*((M-1)**d)*M**(k-d)*(-1)**((S & f).bit_count())
        weights.append(w)
    assert sum(weights) == den and min(weights) >= 0
    for i, j in combinations(range(k), 2):
        dist = [0]*4
        for f, w in enumerate(weights):
            dist[2*((f >> i) & 1)+((f >> j) & 1)] += w
        assert dist == [den//4]*4
    return weights


def exact_law(q, k, s):
    # Count the raw words by their affine image relative to ONE fixed line.
    # At each i there are 2*M equally likely gate/flag assignments.
    M = 1 << s
    raw = [0]*(1 << k)
    for a in range(q):
        for v in range(q):
            weights = [1]
            for i in range(k):
                z = a ^ times(i, v, q)
                yes = 2*M-1 if z == 0 else 1 if z == 1 else M
                weights = [w*(2*M-yes) for w in weights]+[w*yes for w in weights]
            raw = [x+y for x, y in zip(raw, weights)]
    assert sum(raw) == q*q*(2*M)**k
    # Subtract the old all-bypass contribution and add the corrected one.
    corrected = [x-q*q+w for x, w in zip(raw, correction(k, q, s))]
    assert corrected == [q*q*M**k]*(1 << k)
    assert k < 4 or len(set(raw)) > 1
    return len(raw)


def scan():
    # The correction need not be a law on tiny blocks. For q=8, k=6, s=1
    # the all-positive sign has this unnormalized, negative weight.
    assert 8**2-2*(comb(6, 4)*4+1) == -58
    outcomes = sum(exact_law(q, k, s) for q, k, s in
                   [(2, 2, 1), (4, 3, 1), (4, 4, 1), (8, 4, 1),
                    (8, 5, 1), (16, 6, 1), (16, 4, 2)])
    scales = seeds = 0
    for J in range(12, 321):
        n, s, q = 1 << J, J.bit_length(), 1 << (J//4)
        assert q*(q+1) <= n and 2*(J//4)+s+1 <= n
        assert n//(q*(q+1)) >= (1 << (J//2-1))
        for k in range(2, 13):
            if k > q or (1 << (1+k+k*s)) > q*q:
                continue
            suffix = 2*n-2*(J//4)-s-1
            bits = 4*(J//4)+k*s+k+2*(J//4)+2*suffix+k-1
            assert bits == 4*n+2*(J//4)+(k-2)*s+2*k-3 <= 5*n
            seeds += 1
            if J in (80, 128, 256) and k <= 7:
                correction(k, q, s)
                scales += 1
    return outcomes, scales, seeds


if __name__ == "__main__":
    print("plane parametrizations and projected pair laws", *geometry())
    print("corrected atoms, scheduled laws and seed budgets", *scan())
