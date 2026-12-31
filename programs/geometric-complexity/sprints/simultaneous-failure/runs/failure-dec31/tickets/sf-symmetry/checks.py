"""Exact checks for the lower-bound identities. No formulation is built."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def paired_changes(n, d):
    # Scale all prices by a common integer. Arbitrary row offsets absorb
    # support values and the dot product against a fixed added point.
    m = (n - 2) // d
    shapes = list(combinations(range(m), 2))
    scale = 8 * (n * (n + 1) // 2) * len(shapes)
    t = {e: (-1) ** k * (k + 1) for k, e in enumerate(shapes)}
    assert 4 * n * (n + 1) // 2 * max(map(abs, t.values())) < scale
    entries = 0
    for root in range(0, n - 1, 2):
        c, f = root, root + 1
        labels = [a for a in range(n) if a not in (c, f)][::-1]
        groups = [labels[i*d:(i+1)*d] for i in range(m)]
        # Work in the original display with singles entered on the diagonal.
        price = {(a, a): scale for G in groups for a in G}
        price.update({(a, b): -2*scale for G in groups for a, b in combinations(G, 2)})
        price.update({(a, b): t[i, j] for i, j in shapes
                      for a in groups[i] for b in groups[j]})

        def switched(a, b):
            s = {a: c, c: a, b: f, f: b}
            return {(s.get(u, u), s.get(v, v)): w for (u, v), w in price.items()}

        def signs(G, a):
            return ((G[0], -1), (G[a], 1))

        def word(i, j, a, b):
            return frozenset(G[a if h == i else b if h == j else 0]
                             for h, G in enumerate(groups))

        axes = [(i, j, a, b) for i, j in shapes
                for a, b in product(range(1, d), repeat=2)]
        words = {w for i, j, a, b in axes for x, y in product((a, 0), (b, 0))
                 for w in (word(i, j, x, y),)}
        for i, j, a, b in axes:
            rows = [(switched(x, y), sx*sy, 31*x*y + 17*x - y)
                    for x, sx in signs(groups[i], a)
                    for y, sy in signs(groups[j], b)]
            # Minus the four-row difference of slacks.
            vals = {z: sum(s * (sum(w for (u, v), w in row.items()
                                      if u in z and v in z) - offset)
                           for row, s, offset in rows) for z in words}
            for k, l, h, r in axes:
                value = (vals[word(k, l, h, r)] - vals[word(k, l, h, 0)]
                         - vals[word(k, l, 0, r)] + vals[word(k, l, 0, 0)])
                expected = t[i, j]*(1 + (a == h))*(1 + (b == r)) if (i, j) == (k, l) else 0
                assert value == expected
                entries += 1
    return entries


def determinant_test(blocks, mult):
    # Expand the determinant in block variables over the integers for a
    # nonsymmetric comparison. Variables on one block are identical.
    n = blocks * mult
    coeffs = Counter()
    for pi in permutations(range(n)):
        sign = (-1) ** sum(pi[i] > pi[j] for i, j in combinations(range(n), 2))
        terms = Counter({(0,) * blocks: sign})
        for i, j in enumerate(pi):
            step = Counter()
            for exp, c in terms.items():
                step[exp] -= c * (3*i*i + 7*j + i*j + 2)
                if i == j:
                    power = list(exp)
                    power[i // mult] += 1
                    step[tuple(power)] += c
            terms = step
        coeffs.update(terms)
    assert coeffs[(mult,) * blocks] == 1
    assert all(not val or sum(exp) < n or exp == (mult,) * blocks
               for exp, val in coeffs.items())
    return sum(x != 0 for x in coeffs.values())


def incidence_test():
    # Give each possible tag including empty and singleton tags arbitrary
    # unequal multiplicities. Count it at most once at each spare pair.
    count = 0
    for n in range(8, 36):
        tags = [tag for size in range(3) for tag in combinations(range(n), size)
                for _ in range((sum(tag) + n) % 4 + 1)]
        roots = [set((a, a+1)) for a in range(0, n - 1, 2)]
        charges = [sum(bool(r.intersection(t)) for t in tags) for r in roots]
        assert sum(charges) <= 2 * len(tags)
        for d in range(2, (n-2)//2 + 1):
            pairs, q = comb((n-2)//d, 2), (d-1)**2
            deficits = [min(pairs*q, (q+1)*p) for p in charges]
            assert sum(deficits) <= 2*(q+1)*len(tags)
            count += 1
    return count


if __name__ == "__main__":
    print("Mixed entries", sum(paired_changes(n, d) for n, d in
          [(8, 2), (11, 2), (11, 3), (14, 3), (15, 4), (16, 2)]))
    print("Determinant term counts", [determinant_test(a, b) for a, b in
          [(3, 1), (2, 2), (2, 3), (2, 4)]])
    print("Incidence tests", incidence_test())
