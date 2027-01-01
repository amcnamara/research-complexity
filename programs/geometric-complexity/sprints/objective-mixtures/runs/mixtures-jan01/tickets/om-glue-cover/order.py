"""Exact checks of the permutahedron obstruction."""
from collections import defaultdict
from itertools import combinations
from math import comb


def formula(n):
    b = n//2
    return 4*comb(b, 3) + n%2 * comb(b, 2)


def cap(n):
    best = 0
    for b in range(n//2+1):
        for d in range(min(b, n-2*b)+1):
            u = n-2*b-d
            simple = b-d
            count = 4*comb(b, 3)
            count += u*(comb(simple, 2) + 2*simple*d + 4*comb(d, 2))
            if u >= 2:
                count += 2*b
            if u >= 3:
                count += 1
            best = max(best, count)
    assert best == formula(n)


def paired(n):
    m = n//2
    bank = list(range(n))
    signals = defaultdict(int)
    edges = list(combinations(bank, 2))
    # Distinct powers give exact incidence signatures of the tight atoms.
    bit = 1
    for row in combinations(bank, 3):
        if len({i//2 for i in row}) < 3:
            for f in combinations(row, 2):
                signals[f] += bit
            bit *= 2
    assert set(signals) == set(edges)
    def order(f):
        # Positive signs in the paired bank precede negative ones at an odd tie.
        return (signals[f], -f[0] % 2 == 0)
    sorted_edges = sorted(edges, key=order)
    achieved = set()
    for row in combinations(bank, 3):
        if len({i//2 for i in row}) < 3:
            continue
        updated = signals.copy()
        for f in edges:
            updated[f] *= 3
        for f in combinations(row, 2):
            updated[f] += 1
        if all(updated[x] <= updated[y] for x, y in zip(sorted_edges, sorted_edges[1:])):
            achieved.add((tuple(i//2 for i in row), tuple(i%2 ^ (row[0]%2) for i in row)))
    assert len(achieved) == formula(n)
    return len(achieved)


def star(n):
    # For each subset reconstruct the unique price from the zero
    # coordinates and equal remaining private pair frequencies.
    leaves = list(combinations(range(1, n), 2))
    signatures = set()
    for mask in range(1, 1 << len(leaves)):
        scores = {e: (mask >> i) & 1 for i, e in enumerate(leaves)}
        for j in range(1, n):
            scores[0, j] = sum(scores[e] for e in leaves if j in e)
        assert sum(scores.values()) == 3*mask.bit_count()
        assert min(x for x in scores.values() if x) == 1
        assert max(scores[e] for e in leaves) == 1
        signatures.add(tuple(scores[e] for e in leaves))
    assert len(signatures) == (1 << len(leaves))-1
    return len(signatures)-len(leaves)


if __name__ == "__main__":
    for N in range(28, 301):
        cap(N)
    print("paired patterns", [paired(n) for n in range(7, 16)])
    print("non-pure star vertices", [star(n) for n in range(4, 8)])
