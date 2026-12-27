"""Finite tests of the simultaneous subspace condition and the two rank bounds."""
from itertools import combinations, product
from math import comb, prod
from random import Random

from exterior import anf, positions, price, toggle


def echelon(rows):
    pivots = {}
    for x in rows:
        while x:
            p = 1 << (x.bit_length()-1)
            if p not in pivots:
                pivots[p] = x
                break
            x ^= pivots[p]
    return pivots


def derivative_profile(F):
    d, = {x.bit_count() for x in F}
    result = []
    for k in range(d+1):
        vectors, labels = {}, {}
        for mon in F:
            for I in combinations(positions(mon), k):
                a = sum(I)
                b = mon ^ a
                labels.setdefault(b, len(labels))
                vectors[a] = vectors.get(a, 0) ^ (1 << labels[b])
        result.append(len(echelon(vectors.values())))
    return result


def expand(F, pivots):
    """Coordinates in the basis of pivot rows completed by nonpivot unit vectors."""
    inverse = {}
    for p, row in sorted(pivots.items()):
        y = p
        for q in positions(row ^ p):
            y ^= inverse.get(q, q)
        inverse[p] = y
    ans = set()
    for mon in F:
        tmp = {0}
        for b in positions(mon):
            res = set()
            for y in tmp:
                for z in positions(inverse.get(b, b) & ~y):
                    toggle(res, y | z)
            tmp = res
        ans ^= tmp
    return ans


def outside(F, pivots):
    mask = sum(pivots)
    return max((m & ~mask).bit_count() for m in expand(F, pivots))


def circuits():
    rng = Random(227)
    tested = layers = deficient = top_count = 0
    for g in range(1, 8):
        for j in range(100):
            n = 5+j % 4
            gates = []
            for i in range(g):
                limit = 1 << (n+i+1)
                a, b = rng.randrange(limit), rng.randrange(limit)
                if i and j % 2:
                    a |= limit >> 1
                gates.append((a, a if (i+j) % 11 == 0 else b))
            out = rng.randrange(1 << (n+g+1)) | (1 << (n+g))
            P = anf(n, gates, out) - {0}
            rows = [out]+[z for gate in gates for z in gate]
            W = echelon(x & ~1 for x in rows)
            base = [(p, w) for p, w in W.items() if p < 2 << n]
            rho = len(W)-len(base)
            deficient += rho < g
            rng.shuffle(base)
            L = dict(base[:g+1])
            degrees = {m.bit_count() for m in P}
            for d in degrees:
                h = g+1-d
                F = {m for m in P if m.bit_count() == d}
                assert outside(F, L) <= h
                profile = derivative_profile(F)
                assert all(x <= comb(d, k)*price(g, h) for k, x in enumerate(profile))
                if d == max(degrees):
                    assert sum(profile) <= 2**d*sum(comb(g, q)*2**(h-q) for q in range(h+1))
                    top_count += 1
                layers += 1
            tested += 1
    print("DAGs", tested, "deficient", deficient, "layers", layers, "tops", top_count)


def flat():
    # A rank-four affine indicator whose degree-three layer has more
    # independent derivatives than the entire function has translates.
    F = {0}
    for i in range(4):
        row = [1 << j for j in range(1, 16) if j >> i & 1]
        G = set() if i == 0 else F.copy()
        for m in F:
            for b in row:
                toggle(G, m | b)
        F = G
    p = derivative_profile({m for m in F if m.bit_count() == 3})
    assert p == [1, 10, 10, 1]
    assert max(m.bit_count() for m in F) == 4
    print("single affine indicator, lower layer", p)


def selected(parts):
    # Increasing bit order here is the reverse of increasing weight.
    m = sum(parts)
    F, i = {0}, 0
    for j, k in enumerate(parts):
        y = sum(9 << (4*t) for t in range(i, i+k))
        z = sum(6 << (4*t) for t in range(i, i+k))
        F = {old | choice | (1 << (4*m+j)) for old in F for choice in (y, z)}
        i += k
    return F


def subspaces(n):
    # Reduced echelon form with the highest nonzero bit as pivot.
    for mask in range(1 << n):
        pivots = list(positions(mask))
        pairs = [(p, q) for p in pivots for q in positions((p-1) & ~mask)]
        for bits in range(1 << len(pairs)):
            V = {p: p for p in pivots}
            for i, (p, q) in enumerate(pairs):
                if bits >> i & 1:
                    V[p] ^= q
            yield V


def sharp():
    for t in range(1, 6):
        weights = [w << (2*i) for i in range(2*t) for w in (1, 2, 3)]
        assert len(set(weights)) == len(weights)
        F = {0}
        for i in range(2*t):
            F = {m | (s << (3*i)) for m in F for s in (3, 4)}
        face = {m for m in F if m.bit_count() == 3*t}
        assert len(face) == comb(2*t, t)
        assert len({sum(weights[i] for i in range(6*t) if m >> i & 1)
                    for m in face}) == 1
        assert {(1 << (6*t))-1-m for m in face} == face
        assert max(m.bit_count() for m in F) == 4*t
    print("sharp examples", t)


def test_selected():
    rng = Random(805)
    cases = tested = 0
    for m in range(1, 5):
        for cuts in product((0, 1), repeat=m-1):
            ends = [0]+[j+1 for j, x in enumerate(cuts) if x]+[m]
            parts = [b-a for a, b in zip(ends, ends[1:])]
            F = selected(parts)
            n, d = 4*m+len(parts), 2*m+len(parts)
            assert all(v.bit_count() == d for v in F)
            if m <= 4:
                assert sum(derivative_profile(F)) == prod(2*(2**(2*k+1)-2) for k in parts)
            candidates = subspaces(n) if m == 1 else (
                echelon(rng.randrange(1 << n) for _ in range(rng.randrange(n+1)))
                for _ in range(60 if m <= 3 else 4))
            for V in candidates:
                mask = sum(V)
                transformed = outside(F, V)
                worst = max((x & ~mask).bit_count() for x in F)
                assert 2*transformed >= 2*worst >= n-len(V)
                tested += 1
            cases += 1
    assert 2**12 * 37**37 < 3**12 * 36**36  # translation bound at t=1/36
    print("ordered partitions", cases, "subspaces", tested)


if __name__ == "__main__":
    circuits()
    flat()
    sharp()
    test_selected()
