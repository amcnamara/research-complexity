"""Finite controls for binary_price.md. Standard library only."""

from itertools import combinations, product
from fractions import Fraction as F
from math import comb


def tests():
    # Bit i in t is its answer on label i. Bit zero always vanishes.
    labels = range(4)
    tests = range(2, 16, 2)
    values = lambda t, l: (t >> l) & 1
    pairs = 0
    for t, u in product(tests, repeat=2):
        possible = False
        for enc in range(16):
            # Any two unary decoders work iff the bit's fibers are monochromatic.
            if all(values(enc, i) != values(enc, j) or
                   (values(t, i), values(u, i)) == (values(t, j), values(u, j))
                   for i, j in combinations(labels, 2)):
                possible = True
        assert possible == (t == u)
        pairs += 1
    # An exact forcing code with four labels has to be a permutation.
    feasible = 0
    for enc in product(labels, repeat=4):
        if all(enc[i] != enc[j] or all(values(t, i) == values(t, j) for t in tests)
               for i, j in combinations(labels, 2)):
            feasible += 1
    assert feasible == 24
    print("ordered test pairs", pairs, "feasible forcing codes", feasible)


def covers(n, t):
    # A rectangle is largest at fixed right side when all compatible
    # ordinary words and the special supplier are included.
    questions = list(product(range(n), range(t)))
    words = list(product(range(t), repeat=n))
    cap = F(1, n*t)
    peak = F(0)
    for k in range(1, n*t + 1):
        for cols in combinations(questions, k):
            count = sum(all(x[u] == a for u, a in cols) for x in words)
            peak = max(peak, F(k*count, n*len(words)))
    assert peak == cap
    print("nonempty right sides", 2**(n*t)-1, "peak mass", peak)


def private_partitions():
    # Restricted to three tests. Compare the exact table cost on every
    # two-cell partition, up to swapping message names.
    n, t = 2, 3
    words = list(product(range(t), repeat=n))
    best = t
    for bits in product((0, 1), repeat=len(words)-1):
        enc = (0,) + bits
        price = max(len({x[u] for x, f in zip(words, enc) if f == m})
                    for m in range(2) for u in range(n))
        best = min(best, price)
    assert best == t
    print("supplier partitions", 2**(len(words)-1), "least maximum table bits", best)


def reports():
    # Every one-bit report decoder at fixed supplier name and row. Choose
    # its best report on each table, permitting arbitrary observer encoding.
    t = 7
    words = range(1 << t)
    best = min(sum(min((v ^ a).bit_count(), (v ^ b).bit_count()) for v in words)
               for a in words for b in words)
    assert best == sum(comb(t, i)*min(i, t-i) for i in range(t+1)) == 308
    print("ordered report decoders", len(words)**2, "minimum uniform error", F(best, t*len(words)))
    assert F(best, t*len(words)) > F(1, 3)


if __name__ == "__main__":
    tests()
    covers(2, 7)
    private_partitions()
    reports()
