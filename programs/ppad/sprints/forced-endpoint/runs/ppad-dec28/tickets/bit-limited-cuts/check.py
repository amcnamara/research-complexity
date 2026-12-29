"""Small exact checks for the selector path restriction and common cut bounds.

All instances are fixed below. The code uses only the standard library.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def words(n):
    return product((0, 1), repeat=n)


# The vertices of the six-cycle are in cyclic order. Edge order is cyclic
# too, but some printed edges point against traversal.
edges = ((0, 1), (2, 1), (2, 3), (3, 4), (5, 4), (0, 5))
paths = (((0, 1, 2), (5, 4, 3)), ((0, 1, 2, 3), (5, 4)), ((1, 0), (2, 3), (5, 4)))
V = frozenset(range(6))
ones = (1,) * 6
zeros = (0,) * 6


def endpoints(colour, source):
    # Entries in units of one target atom. Include the disabled head.
    table = {(colour, 1, zeros, zeros, zeros, zeros, zeros, zeros): 1}
    if source:
        table[0, 0, zeros, zeros, zeros, zeros, zeros, zeros] = 1
    for a in words(6):
        for d in words(6):
            z = tuple(a[e[bit]] for e, bit in zip(edges, d))
            f = tuple(a[i] * (1 - bit) for (i, _), bit in zip(edges, d))
            g = tuple(a[j] * bit for (_, j), bit in zip(edges, d))
            table[colour, 0, ones, a, d, z, zeros, zeros] = 1
            table[colour, 1, ones, a, d, z, f, g] = 1
    assert len(table) == 8193 + source
    return table


def pinned(path_set):
    ids = {frozenset(e): i for i, e in enumerate(edges)}
    return {ids[frozenset((u, v))]: j % 2
            for path in path_set for j, (u, v) in enumerate(zip(path, path[1:]))}


def project(table, path_set):
    pins = pinned(path_set)
    out = Counter()
    for (_, t, h, a, d, z, _, _), value in table.items():
        if t or h != ones:
            continue
        if any(z[i] != pins[i] if i in pins else d[i] != 0 for i in range(6)):
            continue
        row = tuple(a[path[0]] for path in path_set)
        col = tuple(a[path[-1]] ^ ((len(path) - 1) % 2) for path in path_set)
        out[row, col] += value
    return out


def small_rank(table, cut):
    # For these examples only the data in 'cut' sit on the first side.
    # Count independent columns of length at most sixteen over the rationals.
    cols = {}
    for (c, t, h, a, d, z, f, g), w in table.items():
        x = sum(a[v] << i for i, v in enumerate(sorted(cut)))
        y = c, t, h, tuple(a[v] for v in sorted(V - cut)), d, z, f, g
        cols.setdefault(y, {})[x] = Fraction(w)
    basis = {}
    for col in cols.values():
        while col:
            i = min(col)
            if i not in basis:
                basis[i] = {j: a / col[i] for j, a in col.items()}
                break
            a = col[i]
            for j, b in basis[i].items():
                entry = col.get(j, 0) - a * b
                if entry:
                    col[j] = entry
                else:
                    col.pop(j, None)
        if len(basis) == 2 ** len(cut):
            break
    return len(basis)


def check_paths():
    trials = 0
    for colour, source in words(2):
        law = endpoints(colour, source)
        weighted = {w: (-1) ** i * (i + 1) for i, w in enumerate(law)}
        for family in paths:
            counts = project(law, family)
            signed = project(weighted, family)
            for x, y in product(words(len(family)), repeat=2):
                expected = 1
                for u, v, path in zip(x, y, family):
                    if u > v:
                        expected = 0
                    elif u < v:
                        expected *= 2 * (len(path) - 1)
                assert counts[x, y] == expected
                if x == y:
                    assert signed[x, y] != 0
                if x > y:
                    assert signed[x, y] == 0
                trials += 1
    print("six-cycle matrix cells", trials)


def check_cancellation():
    law = endpoints(1, False)
    family = paths[0]
    # Both paths have even length. A row 11 against a column 00 is illegal
    # but the pins in the common projection do not discard this term.
    z = tuple(pinned(family).get(i, 0) for i in range(6))
    spike = (1, 0, ones, (1, 0, 0, 0, 0, 1), zeros, z, zeros, zeros)
    assert spike not in law
    large = 2**120
    forced = project(law, family)
    bad_cell = ((1, 1), (0, 0))
    for A, B in [({0, 2, 4}, {1, 2, 3}), ({0, 1}, {0, 1, 2, 3})]:
        # Equate bits across B separately inside A and its complement.
        pairs = [p for part in (A, V - A)
                 for p in zip(sorted(part & B), sorted(part - B))]
        rect = {}
        for y in words(len(pairs)):
            a = [0] * 6
            for (i, j), bit in zip(pairs, y):
                a[i] = a[j] = bit
            w = (1, 0, (0, 1, 1, 1, 1, 1), tuple(a), zeros, zeros, zeros, zeros)
            rect[w] = large
        assert not set(rect) & set(law)
        assert small_rank(rect, A) == 1
        assert small_rank(rect, B) == 2 ** len(pairs)
        for term in (rect, {spike: -large}):
            second = law | {w: -v for w, v in term.items()}
            assert all(term.get(w, 0) + second[w] == law.get(w, 0) for w in second)
            first_image, second_image = project(term, family), project(second, family)
            assert all(first_image[x, y] + second_image[x, y] == forced[x, y]
                       for x, y in product(words(2), repeat=2))
            if spike in term:
                assert first_image[bad_cell] == -large and second_image[bad_cell] == large
            ranks = small_rank(term, A), small_rank(second, B)
            for path_set in paths:
                bias = [abs(sum((path[0] in cut) - (path[-1] in cut)
                                for path in path_set)) for cut in (A, B)]
                assert sum(Fraction(r, 2**b) for r, b in zip(ranks, bias)) >= 1
            print("nested" if A < B else "crossing", "spike" if spike in term else "box",
                  "first on other cut", small_rank(term, B), "charged ranks", ranks)


def all_pairs():
    # For the path on eight vertices, all partial disjoint path families
    # arise from ordered endpoints paired consecutively. On the clique any
    # equally large disjoint start and end sets can use one-edge paths.
    names = range(8)
    cuts = [frozenset(c) for size in (3, 4, 5) for c in combinations(names, size)
            if 0 in c]
    assert len(cuts) == 91
    potential = [v for v in product((-1, 0, 1), repeat=8) if sum(v) == 0]

    def path_ok(v):
        seq = [x for x in v if x]
        return all(a == -b for a, b in zip(seq[::2], seq[1::2]))

    for clique in (False, True):
        families = [v for v in potential if clique or path_ok(v)]
        capacity, passes = {}, {}
        for A in cuts:
            if clique:
                capacity[A] = min(len(A), 8 - len(A))
            else:
                crossings = [i for i in range(7) if (i in A) != (i+1 in A)]
                capacity[A] = max(len(s) for r in range(5) for s in combinations(crossings, r)
                                  if all(a + 1 < b for a, b in zip(s, s[1:])))
            vals = [abs(sum(v[i] for i in A)) for v in families]
            assert max(vals) == capacity[A]
            for t in range(5):
                passes[A, t] = sum(1 << i for i, val in enumerate(vals) if val >= t)
        crossing = nested = disjoint = 0
        for A, B in combinations(cuts, 2):
            a, b = capacity[A], capacity[B]
            # Harmonic threshold minus one half, rounded up.
            d = Fraction(a * b, a + b) - Fraction(1, 2)
            need = -(-d.numerator // d.denominator)
            assert need >= min(a, b) // 2
            assert passes[A, need] & passes[B, need]
            if A - B and B - A and set(names) - (A | B):
                crossing += 1
            else:
                nested += 1
            if not clique and not any(((i in A) != (i+1 in A)) and
                                      ((i in B) != (i+1 in B)) for i in range(7)):
                disjoint += 1
        assert crossing + nested == 4095
        if not clique:
            assert disjoint
        print("clique" if clique else "path", "families", len(families),
              "crossing", crossing, "nested up to reversal", nested,
              "disjoint crossing edge sets", disjoint)
        if clique:
            half = [A for A in cuts if len(A) == 4]
            count = 0
            for A, B, C in combinations(half, 3):
                assert passes[A, 1] & passes[B, 1] & passes[C, 1]
                count += 1
            print("three half cuts on clique", count)


def intervals():
    # All possible signed endpoint vectors of partial path families.
    for q, h in ((2, 2), (3, 2), (4, 1)):
        n = 2 * q * h
        cuts = [range(j * h, (j + q) * h) for j in range(q)]
        ceiling = max(min(abs(sum(v[i] for i in A)) for A in cuts)
                      for v in product((-1, 0, 1), repeat=n) if sum(v) == 0)
        assert ceiling == h
        print("cyclic intervals", q, "order", n, "largest minimum bias", ceiling)


if __name__ == "__main__":
    check_paths()
    check_cancellation()
    all_pairs()
    intervals()
