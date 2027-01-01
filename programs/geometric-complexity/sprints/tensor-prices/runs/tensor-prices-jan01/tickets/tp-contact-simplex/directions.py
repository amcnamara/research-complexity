"""Finite matching and subset-label checks for the direction lemma."""

from itertools import combinations, product
from math import comb
from random import Random


def rank(rows):
    """Rank over F2. Every pivot also gives a real rank lower bound."""
    table = {}
    for v in rows:
        while v:
            p = v.bit_length()
            if p in table:
                v ^= table[p]
            else:
                table[p] = v
                break
    return len(table)


def anchor(bits, blocks, extra):
    r = 6
    k = 3*r
    q = 2**bits
    # A label (block, subset bit mask) evaluates at the chosen state.
    labels = [(0, (1 << q)-1)]
    literals = []
    for i in range(blocks):
        start = len(labels)
        labels.extend((i, 1 << j) for j in range(q))
        if q == 2:
            literals.append(start+1)
        else:
            for t in range(bits):
                literals.append(len(labels))
                labels.append((i, sum(1 << j for j in range(q) if j >> t & 1)))
    labels += list(extra)
    spares = list(range(len(labels), k))
    assert len(spares) >= r+2
    words = []
    for x in product(range(q), repeat=blocks):
        w = sum(1 << j for j, (i, u) in enumerate(labels) if u >> x[i] & 1)
        words.append(w)
    edges = {e: 1 << j for j, e in enumerate(combinations(range(k), 2))}
    tight = []
    for a in combinations(range(k), r):
        mask = sum(1 << i for i in a)
        if all(1 <= (w & mask).bit_count() <= 2 for w in words):
            tight.append(sum(edges[e] for e in combinations(a, 2)))
    # Dimension of degree-two functions of categorical states. Independent
    # lower bound from actual words matches the upper bound from tight rows.
    pure = []
    for v in words:
        row = 0
        for (i, j), edge in edges.items():
            a, b = v >> i & 1, v >> j & 1
            # 15 and 5 are odd, so the homogeneous pair expression
            # for the pure loss reduces to this coefficient modulo two.
            if (1-a-b+a*b) % 2:
                row |= edge
        pure.append(row)
    expected = 1+blocks*(q-1)+comb(blocks, 2)*(q-1)**2
    assert rank(pure) == len(edges)-rank(tight) == expected
    checks = 0
    for mask in range(1 << len(literals)):
        a = sum(1 << j for i, j in enumerate(literals) if mask >> i & 1)
        a += sum(1 << j for j in spares[:r-mask.bit_count()])
        for v in words:
            logical = sum(1 << i for i, j in enumerate(literals) if v >> j & 1)
            assert a.bit_count() == r and (a & v).bit_count() == (mask & logical).bit_count()
            checks += 1
    return len(tight), expected, checks


def flips():
    # Count the guaranteed escaping assignments even with arbitrary shifts.
    total = 0
    for v in product((-1, 0, 1), repeat=5):
        if not any(v):
            continue
        vals = [sum(i*j for i, j in zip(v, a)) for a in product((0, 1), repeat=5)]
        for t in range(-5, 6):
            assert 2*sum(x+t != 0 for x in vals) >= len(vals)
            total += len(vals)
    return total


def pivots(blocks, states, sparse):
    # Shifted last-coordinate tests with earlier-label corrections.
    rng = Random(1207)
    p = blocks*states
    basis = list(combinations(range(p), 2))+[(i, i) for i in range(p)]
    def cross(a, b):
        return sum(1 << t for t, (u, v) in enumerate(basis)
                   if (((a >> u & b >> v) ^ (0 if u == v else a >> v & b >> u)) & 1))
    tests = 0
    ranks = []
    for _ in range(16):
        X = []
        for i in range(128):
            if not rng.randrange(2):
                X.append(0)
            elif sparse:
                X.append(1 << rng.randrange(p))
            else:
                X.append(rng.randrange(2**states) << (rng.randrange(blocks)*states))
        eq = []
        for i in range(64, len(X)):
            for j in range(1, 64):
                # Earlier corrections are fixed independently of X.
                eq.append(cross(X[i], X[j] ^ X[rng.randrange(j)]) ^
                          cross(X[i-1], X[rng.randrange(j)]))
        ranks.append(rank(eq))
        tests += len(eq)
    assert max(ranks) == len(basis)
    return tests, ranks


if __name__ == "__main__":
    print("tight masks, codimension, hit checks")
    print(*anchor(2, 1, [(0, 7), (0, 10), (0, 9)]))
    print(*anchor(1, 3, [(0, 2), (1, 1), (2, 3)]))
    print("subset flips", flips())
    print("pivot equations", pivots(2, 4, False), pivots(4, 2, True))
