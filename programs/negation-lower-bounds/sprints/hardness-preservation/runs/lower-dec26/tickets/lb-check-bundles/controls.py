"""Small independent checks of the local bundles argument. Run without -O."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def cycles():
    # Even/odd matchings of a 4m-cycle. There are two global choices only.
    for m in range(3, 21):
        n = 4*m
        edge = [{j, (j+1) % n} for j in range(n)]
        pairs = [(2*i, 2*m + 2*i + 1) for i in range(m)]
        marked = set().union(*map(set, pairs))
        for parity in (0, 1):
            selected = set(range(parity, n, 2))
            assert selected & marked == {pair[parity] for pair in pairs}
        # Remove 0 and 2m. No remaining component meets both bundles.
        for x, y in pairs:
            for comp in (set(range(1, 2*m)), set(range(2*m+1, n))):
                assert not (edge[x] & comp and edge[y] & comp)
        assert 2 < 2**m
    # Chorded 8-cycle. The pure witnesses use three edges in the group.
    # The mixed one sees only two even though ALL choices have witnesses.
    edges = [(j, (j+1) % 8) for j in range(8)] + [(0, 3)]
    A, B = {0, 2, 4}, {1, 3, 5}
    hit = []
    for ids in combinations(range(len(edges)), 4):
        if len({v for i in ids for v in edges[i]}) == 8:
            hit.append((len(A.intersection(ids)), len(B.intersection(ids))))
    assert sorted(hit) == [(0, 3), (1, 1), (3, 0)]
    print("interleaved cycle sizes", 18, "chorded cycle counts", sorted(hit))


def pairing():
    # All option sizes with cap three and four options. A fair pairing has
    # three outcomes, with two pairs in each. Each pair has 64 mask values.
    total = 0
    for widths in product((1, 2, 3), repeat=4):
        edges = [(i, j) for i, w in enumerate(widths) for j in range(w)]
        seen = Counter()
        for partner in (1, 2, 3):
            for pair in ((0, partner), tuple(i for i in (1, 2, 3) if i != partner)):
                names = [(i, j) for i in pair for j in range(3)]
                for mask in range(64):
                    chosen = tuple(e for bit, e in enumerate(names) if mask >> bit & 1)
                    if 0 < len(chosen) < 3 and all(e in edges for e in chosen):
                        seen[chosen] += 1
        for r in (1, 2):
            for word in combinations(edges, r):
                # Each pair containing the support occurs once across
                # the three pairings and contributes exactly one mask.
                uses = len({i for i, _ in word})
                assert seen[word] == comb(4-uses, 2-uses)
                total += 1
    print("one-coordinate inclusion counts", total)


def shattering():
    # All subfamilies of the 3 by 3 alphabet on two coordinates.
    q = 3
    alphabet = range(q)
    words = tuple(product(alphabet, repeat=2))
    tests = 0
    for mask in range(1 << len(words)):
        F = {w for i, w in enumerate(words) if mask >> i & 1}
        for k in (2, 3):
            d = int(any(len({w[j] for w in F}) >= k for j in (0, 1)))
            if any(set(product(x, y)) <= F for x, y in
                   product(combinations(alphabet, k), repeat=2)):
                d = 2
            bound = sum(comb(2, j) * (k-1)**(2-j) * comb(q, k)**j for j in range(d+1))
            assert len(F) <= bound <= k**2 * q**(k*d)
            tests += 1
    print("multiclass counts", tests)


def lifts():
    # All modular circulations of K_3,3 oriented left to right, including
    # zero edges. The four leading entries freely determine the remainder.
    tested = two = 0
    for p in range(2, 7):
        for a, b, c, d in product(range(p), repeat=4):
            r = ((a, b, (-a-b) % p), (c, d, (-c-d) % p),
                 ((-a-c) % p, (-b-d) % p, (a+b+c+d) % p))
            rows = [sum(row)//p for row in r]
            cols = [sum(col)//p for col in zip(*r)]
            two += 2 in rows + cols
            # Exhaust all zero/one rounding tables with the indicated row
            # totals and no positive choice on an edge of zero residue.
            choices = [tuple(combinations([j for j, v in enumerate(row) if v], k))
                       for row, k in zip(r, rows)]
            picks = next(q for q in product(*choices)
                         if [sum(j in s for s in q) for j in range(3)] == cols)
            z = [[v - p*(j in s) for j, v in enumerate(row)] for s, row in zip(picks, r)]
            assert all(sum(v) == 0 for v in [*z, *zip(*z)])
            assert all(abs(z[i][j]) < p and z[i][j] % p == r[i][j]
                       for i, j in product(range(3), repeat=2))
            tested += 1
    print("modular tables and cases requiring two copies at some vertex", tested, two)


def hall():
    # Every two-row, three-column matrix over the composite modulus four.
    # A nonzero coordinate may be active on exactly half of the kernel.
    seen = halves = 0
    vectors = list(product(range(4), repeat=3))
    for a, b in product(vectors, repeat=2):
        A = [a, b]
        K = [x for x in vectors if all(sum(i*j for i, j in zip(x, row)) % 4 == 0
                                       for row in A)]
        t = max(sum(v != 0 for v in x) for x in K)
        frequency = [sum(x[i] != 0 for x in K) for i in range(3)]
        assert all(f == 0 or 2*f >= len(K) for f in frequency)
        halves += any(2*f == len(K) for f in frequency)
        fixed = [i for i, f in enumerate(frequency) if not f]
        assert len(fixed) + 2*t >= 3
        assert any(all(A[r][i] for i, r in zip(fixed, injection))
                   for injection in permutations(range(2), len(fixed)))
        seen += 1
    assert halves
    print("matrices and cases attaining half occupancy", seen, halves)


if __name__ == "__main__":
    cycles()
    pairing()
    shattering()
    lifts()
    hall()
