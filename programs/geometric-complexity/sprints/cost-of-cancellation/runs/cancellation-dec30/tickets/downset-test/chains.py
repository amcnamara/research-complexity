"""Small exhaustive checks for chains.md. Uses zero-based little-endian labels."""
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def subs(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y - 1) & x


def prefix(h):
    return (1 << h) - 1


def capacity(rows, keep):
    # The union of contained downsets is the set of words with all submasks.
    projection = {x & keep for x in rows}
    best = 0
    for center in projection:  # all other masks omit zero
        family = {x ^ center for x in projection}
        size = sum(all(y in family for y in subs(x)) for x in family)
        best = max(size, best)
    return best


def chains(r, m):
    return {sum(prefix(h) << (j*m) for j, h in enumerate(hs))
            for hs in product(range(m+1), repeat=r)}


def check_chains():
    cases = 0
    for r, m in ((1, 8), (2, 4), (3, 3), (4, 2)):
        rows = chains(r, m)
        pairs = [j for j in range(r*m) if j % m != m-1]
        scores = [-sum(((x >> j) & 3) == 2 for j in pairs)
                  for x in range(1 << (r*m))]
        assert {x for x, s in enumerate(scores) if s == max(scores)} == rows
        assert len(rows) == (m+1)**r
        for keep in range(1 << (r*m)):
            expected = prod(min(3, 1 + ((keep >> (j*m)) & prefix(m)).bit_count())
                            for j in range(r))
            assert capacity(rows, keep) == expected
            cases += 1
    # A full payload square and each single extra selector are strongly shattered.
    rows = chains(3, 3)
    payload = 1 | (1 << 3)
    selectors = 7 << 6
    for j in range(6, 9):
        block = payload | (1 << j)
        assert any(all((u | v) in rows for v in subs(block))
                   for u in subs(511 ^ block))
    for flip in subs(selectors):
        assert not {1 << j for j in range(6, 9)} <= {
            (x & selectors) ^ flip for x in rows}
    return cases


def check_interleavings(a, b, m):
    n = b*m
    orders = [p for p in permutations(range(n))
              if all(j % m == 0 or p.index(j-1) < p.index(j) for j in p)]
    assert len(orders) == factorial(n) // factorial(m)**b
    pilots = chains(a, m)
    payloads = chains(b, m)
    labels = {(x, z): ([j for j in range(a*m) if (x >> j) & 1 and
                       (j % m == m-1 or not ((x >> (j+1)) & 1))],
                       [l for l in range(n) if (z >> l) & 1])
              for x, z in product(pilots, payloads)}
    faces = set()
    for rows in product(orders, repeat=a*m):
        scores = {(x, z): len(bits)**2 - (n*n+1)*(len(active)-1)**2
                  - sum(2*rows[j].index(l)+1 for j in active for l in bits)
                  for (x, z), (active, bits) in labels.items()}
        assert max(scores.values()) == 0
        face = frozenset(w for w, v in scores.items() if v == 0)
        expected = {(prefix(j % m+1) << (m*(j//m)), sum(1 << l for l in p[:h]))
                    for j, p in enumerate(rows) for h in range(n+1)}
        assert face == expected
        faces.add(face)
    assert len(faces) == len(orders)**(a*m)
    return len(faces)


def check_layers():
    cases = 0
    for n in range(1, 9):
        for j in range(n+1):
            layer = {sum(1 << a for a in c) for c in combinations(range(n), j)}
            # Permutation symmetry leaves one projection per retained size.
            for d in range(n+1):
                lo, hi = max(0, j-n+d), min(d, j)
                formula = max(sum(comb(z, i) for i in range(z-lo+1)) *
                              sum(comb(d-z, i) for i in range(hi-z+1))
                              for z in range(lo, hi+1))
                assert capacity(layer, prefix(d)) == formula
                cases += 1
            assert capacity(layer, prefix(n-min(j, n-j)))**2 >= len(layer)
    return cases


def check_parity():
    for n in range(3, 10):
        q = (n//2).bit_length()
        scores = {x: -((x & prefix(n)).bit_count() - 2*(x >> n))**2
                  for x in range(1 << (n+q))}
        winners = {x for x, s in scores.items() if s == 0}
        assert len(winners) == 1 << (n-1)
        assert {x & prefix(n-1) for x in winners} == set(range(1 << (n-1)))
        assert all((x & prefix(n)).bit_count() % 2 == 0 for x in winners)
        for mask in range(1 << n):
            if mask.bit_count() <= 2:
                assert sum((-1)**x.bit_count() for x in range(1 << n)
                           if x & mask == mask) == 0
    return 7


if __name__ == "__main__":
    print("chain projections", check_chains())
    print("interleaving faces", [check_interleavings(*args) for args in
                                ((1, 2, 2), (2, 2, 2), (1, 2, 3))])
    print("layer projections by size", check_layers())
    print("parity lifts", check_parity())
