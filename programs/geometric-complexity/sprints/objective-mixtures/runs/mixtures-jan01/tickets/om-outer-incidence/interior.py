"""Exact checks for the fixed-frequency face in interior.md."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

checks = Counter()


def sizes(r):
    m = r//2
    return m, r-m+1, 2*r-m-1


def spectrum(r):
    m, t, f = sizes(r)
    # T count, U count, N count. Each row has probability 1/4.
    counts = [(1, 0, r-1), (2, 0, r-2), (1, 1, r-2), (0, 3, r-3)]
    p = [Fr(sum(row[j] for row in counts), 4*n) for j, n in enumerate((t, 2*m, f))]
    assert p == [Fr(1, t), Fr(1, 2*m), Fr(r-2, f)]
    assert all(Fr(1, r) <= x <= Fr(2, 3) for x in p)
    pairs = [Fr(1, 2*t*(t-1)), Fr(1, 8*t*m), Fr(1, 4*m), Fr(1, 4*m*(m-1)),
             Fr(sum(a*c for a, b, c in counts), 4*t*f),
             Fr(sum(b*c for a, b, c in counts), 8*m*f),
             Fr(sum(c*(c-1) for a, b, c in counts), 4*f*(f-1))]
    assert min(pairs) >= Fr(1, 4*r*r)
    tt, tu, uu, across, tn, un, nn = pairs
    assert (t-1)*tt+2*m*tu+f*tn == (r-1)*p[0]
    assert t*tu+uu+(2*m-2)*across+f*un == (r-1)*p[1]
    assert t*tn+2*m*un+(f-1)*nn == (r-1)*p[2]
    for a, b, j in counts:
        assert Fr(1, 3) <= Fr(f-j, f-1) <= 1
    # Independent orbit count of E XX^T minus the diagonal lower bound.
    # On U there are within-pair differences and pair-sum deviations.
    assert tt <= p[0]*Fr(47, 48)
    assert uu <= p[1]*Fr(47, 48)
    assert p[1]+uu-2*across >= p[1]/48
    assert nn <= p[2]*Fr(47, 48)
    # Remaining 3-dimensional space is constant on each pool.
    mat = [[Fr(sum(row[i]*row[j] for row in counts), 4)
            - (Fr(sum(row[i] for row in counts), 4*48) if i == j else 0)
            for j in range(3)] for i in range(3)]
    for i in range(3):
        assert mat[i][i] > 0
        for j in range(i+1, 3):
            c = mat[j][i]/mat[i][i]
            mat[j] = [x-c*y for x, y in zip(mat[j], mat[i])]
    checks['moments'] += 1


def layers(r):
    m, t, f = sizes(r)
    # Hit range on choosing j positions from a pool of n with a marked.
    def bounds(n, a, j):
        return max(0, a+j-n), min(j, a)

    for empty in range(m+1):
        for double in range(m-empty+1):
            one = m-empty-double
            marked = one+2*double
            # Last type chooses a full pair (0, 1 or 2 marked) plus another endpoint.
            hits = [i+v for i, count in enumerate((empty, one, double)) if count
                    for v in bounds(2*m-2, marked-i, 1)]
            for a, b in product(range(t+1), range(f+1)):
                ranges = []
                for j, k in ((1, 0), (2, 0), (1, 1), (0, 3)):
                    u = bounds(2*m, marked, k) if k < 3 else (min(hits), max(hits))
                    ranges.extend(x+y+z for x, y, z in
                                  zip(bounds(t, a, j), u, bounds(f, b, r-j-k)))
                tight = min(ranges) >= 1 and max(ranges) <= 2
                assert tight == (a == t and b == empty == double == 0)
                checks['orbits'] += 1
                checks['tight_orbits'] += tight


def transfers(r):
    m, t, f = sizes(r)
    small = (m-2)//3
    q = small+2
    T = set(range(t))
    U = set(range(t, t+2*m))
    N = list(range(t+2*m, 3*r))
    assert len(N) == f
    pairs = [(t+2*i, t+2*i+1) for i in range(m)]
    if r % 2:
        pairs = [(b, a) for a, b in reversed(pairs)]
    data = tuple(a for a, b in pairs[:3*small])
    fixed = tuple(a for a, b in pairs[3*small:3*small+2])
    a, c = 0, 1
    H = set(N[:q-1])
    E = set(N[q-1:r-1])
    L = set(data+fixed) | {a, c} | H
    assert len(L) == 4*small+5
    B = frozenset(E | H | {a})
    C = (B-{min(H)}) | {c}
    counts = {(1, 0): t*comb(f, r-1), (2, 0): comb(t, 2)*comb(f, r-2),
              (1, 1): t*2*m*comb(f, r-2), (0, 3): m*(2*m-2)*comb(f, r-3)}
    scale = Fr(1, 8*(q+1)*max(counts.values()))
    for A in combinations(data, small):
        S = set(A+fixed)
        M = frozenset(E | S)
        # Integer q times R_S.
        signed = Counter({B: q})
        for j in S:
            for e in H:
                signed[(B-{e}) | {j}] += 1
                signed[B] -= 1
            signed[(C-{a}) | {j}] += 1
            signed[C] -= 1
        assert sum(signed.values()) == q
        for mask, weight in signed.items():
            typ = (len(mask & T), len(mask & U))
            assert len(mask) == r and typ in {(1, 0), (2, 0), (1, 1)}
            assert Fr(1, 4*counts[typ])-scale*weight/q > 0
            checks['masses'] += 1
        delta = Counter({M: q})
        delta.subtract(signed)
        assert sum(delta.values()) == 0
        assert all(sum(v for W, v in delta.items() if j in W) == 0 for j in range(3*r))
        for i, j in combinations(range(3*r), 2):
            if i in L and j in L:
                continue
            assert sum(v for W, v in delta.items() if i in W and j in W) == 0
            checks['fixed_pairs'] += 1
        # Every mask in signed is tight for every orientation by its type.
        for s, z, *bits in product(range(2), repeat=len(data)+2):
            V = {v for v, bit in zip(data, bits) if bit}
            big = T | {x if x in V else y for x, y in pairs[:len(data)]}
            big.update(x if j < s+1-z else y
                       for j, (x, y) in enumerate(pairs[len(data):]))
            assert len(big) == r+1
            j = len(V.intersection(A))
            loss = z*(1-s)+(s-z)*j+j*(j-1)//2
            hits = len(big & M)
            assert (hits-1)*(hits-2)//2 == loss
            checks['losses'] += 1
        checks['masks'] += 1


if __name__ == '__main__':
    for size in range(8, 101):
        spectrum(size)
    for size in range(8, 17):
        layers(size)
    for size in (16, 17, 22):
        transfers(size)
    print(dict(checks))
