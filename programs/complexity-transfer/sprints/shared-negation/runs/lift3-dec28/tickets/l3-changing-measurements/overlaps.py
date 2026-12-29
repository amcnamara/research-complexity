"""Exhaust finite intersection, timing and communication identities."""
from collections import Counter
from itertools import product


def span(points):
    vs = {0}
    for v in points:
        vs |= {v ^ w for w in vs}
    return frozenset(vs)


def mat(A, c):
    return sum(((row & c).bit_count() % 2) << i for i, row in enumerate(A))


def common():
    # A payload bit of a uniform map on a four-dimensional sum.
    # Enumerate all pairs of dimension at most two in it.
    spaces = {span((p, q)) for p, q in product(range(16), repeat=2)}
    labels = {S: [mat(sorted(S), x) for x in range(16)] for S in spaces}
    grouped = 0
    for V, W in product(spaces, repeat=2):
        for i in set(labels[V & W]):
            pairs = Counter((labels[V][x], labels[W][x]) for x in range(16)
                            if labels[V & W][x] == i)
            assert len(pairs) == len({p[0] for p in pairs}) * len({p[1] for p in pairs})
            assert len(set(pairs.values())) == 1
            grouped += 1
    print("conditional products", grouped)


def positions():
    # Four queries per time and arbitrary changing request order.
    n = 4
    names = [1, 2, 4, 8]
    bases = [names, [1, 3, 5, 9], [8, 12, 14, 15], names]
    assert all(len(span(B)) == 16 for B in bases)
    fresh = 0
    count = 0
    for Z in product(range(16), repeat=n):
        past = set()
        for i, B in enumerate(bases):
            for c in B:
                k = c | ((mat(Z[:i+1], c)) << n)
                if mat(Z, c) >> i & 1:
                    fresh += 1
                    assert k not in past
                past.add(k)
                count += 1
    assert 2*fresh == count
    print("fresh graph directions", fresh, "of", count)
    # Vary two-name groups over the entire space and preserve the
    # order of the requests. Joint overlaps may be nontrivial.
    selected = 0
    common_nonzero = 0
    for aux in product(range(16), repeat=n):
        seen, prev = span(()), []
        for j, c in enumerate(names):
            if c in seen:
                continue
            current = span((c, aux[j]))
            common_data = span(set().union(*(current & old for old in prev)))
            assert c not in common_data
            common_nonzero += len(common_data) > 1
            prev.append(current)
            seen = span(seen | current)
        assert len(prev) >= 2 and len(seen) == 16
        selected += len(prev)
    print("greedy cells", selected, "with nontrivial overlaps", common_nonzero)


def parity():
    # Every rectangle, including a noninjective prefix-to-payload map.
    # The 8 histories have four images and two independent refinements.
    signs = [[(-1)**((x & u).bit_count()) for u in range(4)] for x in range(8)]
    count = 0
    for X, U in product(range(1 << 8), range(1 << 4)):
        bias = sum(signs[x][u] for x, u in product(range(8), range(4))
                   if (X >> x) & (U >> u) & 1)
        assert bias**2 <= 8*X.bit_count()*U.bit_count()
        count += 1
    print("rectangles", count)
    # Optimal one-bit encoders. Giving out a separate single requested
    # parity for free would instead make every answer exact.
    best = max(sum(max(sum(1 for x in range(8) if X >> x & 1 == bit
                           and signs[x][u] == value) for value in (1, -1))
                   for bit, u in product(range(2), range(4))) for X in range(256))
    print("best one-bit agreement", best, "of 32")
    assert best < 32


if __name__ == "__main__":
    common()
    positions()
    parity()
