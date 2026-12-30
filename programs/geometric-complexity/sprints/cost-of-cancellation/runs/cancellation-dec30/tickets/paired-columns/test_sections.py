"""Exact finite checks of the two matching controls. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product


def words(n):
    return list(product((0, 1), repeat=n))


def subsets(seq):
    for k in range(1, len(seq) + 1):
        yield from combinations(seq, k)


def rank(rows):
    pivots = {}
    for row in rows:
        x = list(map(F, row))
        for i, y in pivots.items():
            if x[i]:
                x = [u - x[i] * v for u, v in zip(x, y)]
        if any(x):
            i = next(i for i in range(len(x)) if x[i])
            pivots[i] = [v / x[i] for v in x]
    return len(pivots)


def dim(points):
    return rank([x - y for x, y in zip(u, points[0])] for u in points[1:])


def mixed(a, b, read):
    base = read(a[0], b[0])
    return rank([s - t - u + v for s, t, u, v in
                 zip(read(x, y), read(x, b[0]), read(a[0], y), base)]
                for x in a[1:] for y in b[1:])


def check_paths():
    # Two selectors, two binary choices each. Enumerate allowed permutations.
    arcs = {0: [], 1: [0]}
    first, opts = [], []
    for s in range(2):
        v = 2 + s * 7
        for i in range(v, v + 7):
            arcs[i] = [i]
        first.append(v)
        arcs[0].append(v)
        arcs[v + 2].append(1)
        for i in range(2):
            for bit in (0, 1):
                w = v + 3 + 2 * i + bit
                arcs[v + i].append(w)
                arcs[w].append(v + i + 1)
            opts.append((v + i, w))
    seen = []
    for pi in product(*arcs.values()):
        if len(set(pi)) == len(pi):
            seen.append(tuple(int(pi[0] == a) for a in first) +
                        tuple(int(pi[a] == b) for a, b in opts))
    expected = [tuple(int(i == s) for i in range(2)) +
                tuple(bit * (i == s) for i in range(2) for bit in u)
                for s in range(2) for u in words(2)]
    assert sorted(seen) == sorted(expected)
    assert dim(seen) == 5
    print("matching paths", len(seen))


def check_distributions():
    # Test k=L=2. Verify the independent lift and single-inequality deletions.
    labels = words(3)
    edges = words(2)

    def witness(x, y, t):
        return {(i, j, a, b, c): (x[i] if a else 1 - x[i]) *
                (y[j] if b else 1 - y[j]) * (t if c else 1 - t)
                for i, j in edges for a, b, c in labels}

    def verify(x, y, z):
        for i, j in edges:
            sums = [sum(r * z[i, j, a, b, c] for a, b, c in labels
                        for r in ((1, a, b)[k],)) for k in range(3)]
            assert sums == [1, x[i], y[j]]
        return sum(F(c) * z[i, j, a, b, c] for i, j, a, b, c in z) / 4

    for u in product([0, F(1, 3), 1], repeat=5):
        z = witness(u[:2], u[2:4], u[4])
        assert min(z.values()) >= 0 and verify(u[:2], u[2:4], z) == u[4]

    for i, j in edges:
        for a, b, c in labels:
            x, y = [a] * 2, [b] * 2
            z = witness(x, y, 1 - c)
            z[i, j, a, b, c] -= F(1, 8)
            z[i, j, a, b, 1-c] += F(1, 8)
            assert sum(v < 0 for v in z.values()) == 1
            assert not 0 <= verify(x, y, z) <= 1
    for side, s, i, a in words(4):
        bits = {index: F(1, 4) for index in words(3)}
        bits[side, s, i] = F(5 if a else -1, 8)
        assert sum(not 0 <= v <= F(1, 2) for v in bits.values()) == 1
        x, y = [[bits[d, 0, j] + bits[d, 1, j] for j in range(2)]
                for d in range(2)]
        z = witness(x, y, 0)
        assert min(z.values()) >= 0 and verify(x, y, z) == 0

    grid = list(product(range(2), words(2)))
    def section(u, v):
        return list(witness(u[1], v[1], 0).values())
    assert mixed(grid, grid, section) == 4
    for s in range(2):
        block = [(s, u) for u in words(2)]
        assert mixed(block, block, section) == 4
    tests = 0
    for a, b in product(subsets(words(2)), repeat=2):
        observed = mixed(a, b, lambda x, y: [x[i]*y[j] for i, j in edges])
        assert observed == dim(a) * dim(b)
        tests += 1
    print("fractional grids", 3**5, "deletions", 48, "aggregate subgrids", tests)


def check_cube():
    # Each literal either stands alone or uses both halves of another bit.
    # Enumerate all local choices before imposing consistency between rows.
    lits = list(product(range(4), range(2)))
    covers, tests = set(), 0
    for choices in product(range(4), repeat=8):
        rows = set()
        for (i, a), j in zip(lits, choices):
            if i == j:
                rows.add(((i, a),))
            else:
                for b in range(2):
                    rows.add(tuple(sorted(((i, a), (j, b)))))
        if len(rows) != 8:
            continue
        for word in words(4):
            got = [lit for r in rows if all(word[i] == a for i, a in r)
                   for lit in r]
            assert sorted(got) == list(enumerate(word))
        pairs = set(tuple(i for i, a in r) for r in rows)
        assert sorted(i for p in pairs for i in p) == list(range(4))
        covers.add(frozenset(rows))
        c = sum(len(p) == 2 and p[0] < 2 <= p[1] for p in pairs)
        best = {}
        for a, b in product(subsets(words(2)), repeat=2):
            def section(x, y):
                return [int(all((x + y)[i] == d for i, d in r)) for r in rows]
            key = len(a), len(b)
            best[key] = min(best.get(key, 9), mixed(a, b, section))
            tests += 1
        for (m, h), value in best.items():
            assert value == max(0, (m-1).bit_length() + (h-1).bit_length() - 4 + c)
    assert len(covers) == 10 and tests == 2250
    print("literal choices", 4**8, "optimal partitions", len(covers),
          "partition subgrids", tests)


if __name__ == "__main__":
    check_paths()
    check_distributions()
    check_cube()
