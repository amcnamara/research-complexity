"""Finite falsification checks for the pinned claims, with integer scaling only."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)


def audit(n):
    ps = PRIMES[:n*n + 1]
    words = range(1 << n)
    dim = n*(n+1)//2 + (n+1)*sum(ps)
    # (0,i,j) denotes one of the original coordinates, including i=j.
    # (p,a,-1) denotes an indicator; other (p,a,i) carry bits.
    features = {}
    for x in words:
        bits = [i for i in range(n) if x & (1 << i)]
        features[x] = {(0, i, j) for i, j in combinations_with_replacement(bits, 2)}
        features[x].update((p, x % p, i) for p in ps for i in [-1, *bits])

    # Endpoint extrema of the two affine mask checks, scaled by 8D.
    scale = 8*dim
    assert min(t + 4*z for t in (scale-1, scale+1) for z in (-1, 1)) > 0
    assert max(2*t + 4*z for t in (scale-1, scale+1)
               for z in (-scale-1, -scale+1)) < 0
    totals = Counter()
    for size in range(1, n+1):
        for selected in combinations(words, size):
            totals['lists'] += 1
            used = set.union(*(features[x] for x in selected))
            occupied = {(p, a) for p, a, i in used if i == -1}
            assert len(occupied) < sum(ps)
            for x in selected:
                assert any(sum(y % p == x % p for y in selected) == 1 for p in ps)
            # Every occupied bucket is tested, including all-zero bit payloads.
            copies = Counter()
            for p, a in occupied:
                z = sum(1 << i for i in range(n) if (p, a, i) in used)
                passes = all((q, z % q) in occupied for q in ps)
                assert passes == (z in selected)
                if passes:
                    copies[z] += 1
                else:
                    totals['false_payloads'] += 1
            assert set(copies) == set(selected) and min(copies.values()) > 1
            for y in words:
                if y in selected:
                    continue
                loss = sum(p != 0 for p, _, _ in features[y] - used)
                assert loss >= 1
                for x in selected:
                    # Exact minimum over the whole closed box, by opposite
                    # endpoint choices on the two set differences.
                    margin = scale*loss - len(features[y] ^ features[x])
                    assert margin >= 7*dim
                    totals['comparisons'] += 1

    d = n - (n.bit_length()-1)
    prefix = range(1 << d)
    pairs = list(combinations_with_replacement(range(d), 2))
    for weights in product((-1, 0, 1), repeat=len(pairs)):
        v = dict(zip(((0, i, j) for i, j in pairs), weights))
        values = [sum(v.get(key, 0) for key in features[x]) for x in words]
        best = max(values)
        winners = {x for x in prefix if values[x] == best}
        assert {x for x in words if values[x] == best} == {
            y + (z << d) for y in winners for z in range(1 << (n-d))}
        totals['eligible' if len(winners) == 1 else 'prefix_tie'] += 1

    if n == 3:
        # Collision 2 OR 4 at p=2 yields 6, absent modulo 5.
        assert (2 | 4) == 6 and 6 % 5 not in {2 % 5, 4 % 5}
        # Both true scores strictly negative and equal if every coordinate
        # moves down by the radius, at either scale. A zero placeholder wins.
        assert len(features[2]) == len(features[4]) > 0
    print(n, dim, dict(totals))


if __name__ == '__main__':
    for a, b, z in product((0, 1), repeat=3):
        penalty = a*b - 2*a*z - 2*b*z + 3*z
        assert penalty >= 0 and (penalty == 0) == (z == a*b)
        assert ((a + z - 1)**2 == 0) == (z == 1-a)
    for length in (2, 3, 4):
        audit(length)
