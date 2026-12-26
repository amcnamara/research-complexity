"""Finite adverse cases for lb-copy. Run with Python 3.12+ from any directory."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb


def incidence():
    examples = 0
    for k in range(1, 11):
        for d in range(1, k + 1):
            for b in range(10):
                for p in range(b + 1):
                    shared = b - p
                    pool = (k * shared + d - 1) // d
                    n = k * p + pool
                    rows = []
                    for r in range(k):
                        private = range(p * r, p * (r + 1))
                        other = (k * p + (r * shared + j) % pool for j in range(shared))
                        rows.append(set(private).union(other))
                    deg = Counter(x for row in rows for x in row)
                    assert all(len(row) == b and sum(deg[x] == 1 for x in row) >= p
                               for row in rows)
                    assert len(deg) == n and max(deg.values(), default=0) <= d
                    assert k * b <= d * n - (d - 1) * k * p
                    assert k * b > d * (n - 1) - (d - 1) * k * p
                    examples += 1
    print("incidence tables with minimal ambient size", examples)


def seed():
    # Scaled Harnik–Raz witness system. Nonconstant affine maps on 11 points.
    m, k = 11, 3
    hits = set()
    for slope, intercept in product(range(m), repeat=2):
        vals = {(slope * j + intercept) % m for j in range(1, k + 1)}
        if 2 * len(vals) >= k:
            hits.add(sum(1 << i for i in vals))
    full = (1 << m) - 1
    bit = [any(x & h == h for h in hits) for x in range(full + 1)]
    yes = [x for x in range(full + 1) if bit[x]]
    no = [x for x in range(full + 1) if not bit[x]]
    l = min(x.bit_count() for x in yes)
    h = max(x.bit_count() for x in no)
    assert h > l
    assert all(bit[x] == bit[((x << 1) & full) | (x >> (m - 1))]
               for x in range(full + 1))
    # Keep the same seed throughout the recursive branches, root arbitrary.
    for x, b in enumerate(bit):
        for root in [0, 1]:
            y = b
            for _ in range(5):
                y = (y + y + b >= 2)
            assert (y + y + root >= 2) == b
    # Repeat the wires in mask twice. Use the actual weight difference,
    # including witnesses that minimize or maximize the weighted score.
    tight = 0
    for mask in range(full + 1):
        def wt(x):
            return x.bit_count() + (x & mask).bit_count()
        gap = max(map(wt, no)) - min(map(wt, yes))
        assert m * gap >= (h - l) * (m + mask.bit_count())
        tight += m * gap == (h - l) * (m + mask.bit_count())
    assert tight >= 2
    print("affine seed, yes/no weights, repetition maps, equality",
          (m, k), (l, h), full + 1, tight)


def fragment():
    # Exact first-mask calculation from sampling.md for all nonempty families
    # of pairs on four points, including nonuniform masses and tied labels.
    pairs = [a for a in range(16) if a.bit_count() == 2]
    tests = 0
    for size in range(1, 5):
        for labels in combinations_with_replacement(pairs, size):
            for r in (0, 1):
                lost = 0
                upper = 0
                for mask in range(16):
                    for t in labels:
                        image = t | mask
                        lost += not any(u & image == u and (u & t).bit_count() <= r
                                        for u in labels)
                    # Count possible preimages at each fixed forced mask.
                    contained = [u for u in labels if u & mask == u]
                    if contained:
                        upper += 4 * sum((t & contained[0]).bit_count() > r
                                         for t in labels)
                assert lost <= upper
                tests += 1
    print("first-mask loss tests", tests)


def fair_masks():
    # A repeated signal always appears at both of its ports. The coin tosses
    # still sample occurrences separately. Compare two ways to compute E[V^B].
    samples = [0b000011, 0b001111, 0b001100, 0b110000, 0b110011, 0b110000]
    for b in range(1, 6):
        masks = range(64)
        lhs = sum(Fraction(sum(not (a & j) for a in samples), len(samples)) ** b
                  for j in masks) / len(masks)
        sums = Counter({0: 1})
        for _ in range(b):
            nxt = Counter()
            for u, ways in sums.items():
                for a in samples:
                    nxt[u | a] += ways
            sums = nxt
        rhs = sum(Fraction(ways, 1 << u.bit_count()) for u, ways in sums.items())
        assert lhs == rhs / (len(samples) ** b)
    # A family satisfying (10) with equality on some sets. Check every
    # possible reachable parent size up to B via the exact counting recurrence.
    b, n = 32, 512
    dist = [1]
    for i in range(b):
        nxt = [0] * (i + 2)
        for u, count in enumerate(dist):
            assert 16 * u <= n
            nxt[u] += u * count
            nxt[u + 1] += (n - u) * count
        dist = nxt
    value = sum(Fraction(c, 2**i) for i, c in enumerate(dist)) / n**b
    assert value <= Fraction(17, 32)**b + Fraction(1, 2**b)
    assert 2 * Fraction(17, 24)**b + Fraction(1, 2**b) < Fraction(1, 2**(b//16))
    print("fair-mask moment identities", 5, "containment boundary", (b, n))


def sparse_masks():
    # Exact second moment for rational omission probability, without
    # assuming independent activations. Use a multiset with intersecting pairs.
    samples = list(combinations(range(8), 2)) + [(1, 5), (1, 5)]
    omit = Fraction(7, 10)
    second = sum(Fraction(sum(all(not j & (1 << i) for i in t) for t in samples),
                          len(samples))**2
                 * omit**(8 - j.bit_count()) * (1 - omit)**j.bit_count()
                 for j in range(256))
    expected = sum(omit**len(set(a + b)) for a in samples for b in samples)
    assert second == expected / len(samples)**2
    # Disjoint groups of t tied wires, 1024 equiprobable groups.
    # A group is missed with probability 1/2, independently across groups.
    groups = 1024
    tail = sum(comb(groups, i) for i in range(3 * groups // 4 + 1, groups + 1))
    assert Fraction(tail, 2**groups) <= Fraction(4, groups)
    print("sparse-mask intersection identity, tied groups", len(samples), groups)


def closure():
    # All increasing bits on four coordinates. Use a large trigger to see
    # actual iterated additions. Repeat in opposite candidate orders.
    cube = range(16)
    subsets = [[a for a in cube if a & x == a] for x in cube]
    cases = errors = multiple = 0
    for table in range(1 << 16):
        g = [(table >> x) & 1 for x in cube]
        if any(not g[x] and any(g[a] for a in subsets[x]) for x in cube):
            continue
        for order in (cube, cube[::-1]):
            terms = []
            snapshots = []
            current = g
            # Single-mask density 1/2, failure trigger 1/4, term cap two.
            while True:
                a = next((a for a in order if a.bit_count() <= 2 and not current[a]
                          and sum(not current[z | a] for z in cube) <= 4), None)
                if a is None:
                    break
                terms.append(a)
                snapshots.append(current)
                current = [current[z] or (a & z == a) for z in cube]
            multiple += len(terms) >= 2
            joint_count = false_count = 0
            for x, y in product(cube, repeat=2):
                union = x | y
                if g[union] or not current[union]:
                    continue
                false_count += 1
                first = next(i for i, a in enumerate(terms) if a & union == a)
                a = terms[first]
                if a & x != a:
                    continue
                joint_count += 1
                assert first == next(i for i, z in enumerate(terms) if z & x == z)
                assert not snapshots[first][a | y]
            assert false_count <= 4 * joint_count and joint_count <= 16 * 4
            cases += 1
            errors += false_count
    assert multiple and errors
    print("ordered closures, multiple additions, false positive pairs", cases, multiple, errors)


def tradeoff():
    # Independent integer parameter checks with large and small scale ratios.
    tested = 0
    for h in [2, 5, 17, 101]:
        for w in [8, 91, 512, 2345]:
            for ell in [8*h, 17*h+1, 103*h]:
                B = w * ell
                L = B // h
                for v in range(1, w+1):
                    u = B // (4*h*v)
                    M = B*u
                    assert 2*u*v <= L and 8*h*v*M >= B*B
                    assert 2 * M * v <= B * L
                    assert 128*B > 64*v+B
                    tested += 1
    print("width and rounding checks", tested)


if __name__ == "__main__":
    incidence()
    seed()
    fragment()
    fair_masks()
    sparse_masks()
    closure()
    tradeoff()
