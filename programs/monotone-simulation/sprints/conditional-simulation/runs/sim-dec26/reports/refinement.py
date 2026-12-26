"""Finite checks for the marked multiplier argument. Run with python3 -B."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

N = 6
WORDS = list(product((0, 1), repeat=N))


def toggle(x, i):
    return x[:i] + (1 - x[i],) + x[i + 1:]


def experiment(x, live):
    path = {}

    def query(i):
        if i in live:
            path[i] = x[i]
        return x[i]

    def prefix(flip=None):
        def bit(i):
            return query(i) ^ (i == flip)
        a = bit(0) or bit(1)
        b = (bit(1) and bit(2)) or ((1 - a) and bit(3))
        return a, b

    p = prefix()
    first = set(path)
    pivots = {i for i in sorted(first) if prefix(i) != p}
    extra = len(path) - len(first)
    suffix = set()

    def fresh(i):
        if i in live:
            suffix.add(i)
        return query(i)

    a, b = p
    c = (1 - a) or (fresh(0) and fresh(4)) or ((1 - b) and fresh(3))
    # Positive continuation at each transcript, including an unqueried bit.
    y = (1 - c) or (x[5] and (x[2] or (1 - b)))
    return tuple(path.items()), (a, b, c), pivots | suffix, pivots, y, extra


def tv(seq):
    return sum(abs(u - v) for u, v in zip([0] + seq, seq + [0]))


def check():
    paths = extra = leaves = shifts = nonzero = 0
    for mask in WORDS:
        live = {i for i, b in enumerate(mask) if b}
        data = {x: experiment(x, live) for x in WORDS}
        groups = defaultdict(list)
        for x, (path, tr, q, u, y, cost) in data.items():
            paths += 1
            extra += cost > 0
            assert u == {i for i in live if data[toggle(x, i)][1][:2] != tr[:2]}
            for i in live:
                other = data[toggle(x, i)]
                assert (i in q) == (i in other[2])
                assert i in q or tr == other[1]
            groups[tuple(x[i] for i in range(N) if i not in live), path].append(x)
        for (_, path), xs in groups.items():
            leaves += 1
            unread = live - set(dict(path))
            assert len(xs) == 2 ** len(unread)
            _, tr, q, _, _, _ = data[xs[0]]
            assert all(data[x][1:3] == (tr, q) for x in xs)
            assert q <= set(dict(path))
            a = len(unread)
            yes = [0] * (a + 1)
            for x in xs:
                yes[sum(x[i] for i in unread)] += data[x][4]
            for p in (Fraction(1, 5), Fraction(1, 2)):
                unit = [p**j * (1-p)**(a-j) for j in range(a + 1)]
                full = [t * comb(a, j) for j, t in enumerate(unit)]
                tilted = [t * count for t, count in zip(unit, yes)]
                assert tv(tilted) <= tv(full)
        # Pair both settings at each live mark. Test every singleton selector.
        for p in (Fraction(1, 5), Fraction(1, 2)):
            lhs, main, delta = ([0] * (N+1) for _ in range(3))
            for x, (_, _, q, _, y, _) in data.items():
                k = sum(x)
                weight = p**k * (1-p)**(N-k)
                for i in q:
                    z = data[toggle(x, i)][4]
                    lhs[k-x[i]] += weight*p*(1-p)*(2*x[i]-1)*(y-z)
                    main[k] += weight*y*(x[i]-p)
                    if x[i]:
                        delta[k-1] += weight*y*(1-p)
                        delta[k] -= weight*y*(1-p)
            assert lhs == [b+c for b, c in zip(main, delta)]
            shifts += len(delta)
            nonzero += sum(v != 0 for v in delta)
    assert extra and nonzero
    print(paths, "paths,", extra, "with extra prefix reads,", leaves, "leaves,",
          shifts, "coefficients,", nonzero, "nonzero corrections")


if __name__ == "__main__":
    check()
