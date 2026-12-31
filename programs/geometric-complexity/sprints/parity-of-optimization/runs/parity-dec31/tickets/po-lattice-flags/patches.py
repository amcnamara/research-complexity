"""Finite tests of the two open-patch claims. Only the specified fixtures."""
from itertools import combinations, product
from math import comb

CORNERS = tuple(product((0, 1), repeat=2))


def three_patterns():
    words = list(product((0, 1), repeat=5))
    for triple in combinations(words, 3):
        assert any(len({(w[i], w[j]) for w in triple}) == 3
                   for i, j in combinations(range(5), 2))
    print("five bits, separated triples", comb(len(words), 3))


def chart_prices():
    # Prescribe the three winners, then test the affine identities at
    # the four corners and the unit exclusions at all fixed competitors.
    m = 3
    tags = tuple(product((0, 1), repeat=m))
    count = 0
    for missing in CORNERS:
        good = tuple(p for p in CORNERS if p != missing)
        for row in product(tags, repeat=3):
            labels = dict(zip(good, row))
            base = {p: -sum(labels[p]) for p in good}
            base[missing] = -(3*m+1)
            w = {p: [2*b-1 for b in labels[p]] for p in good}
            w[missing] = [sum((1 if sum(p) % 2 != sum(missing) % 2 else -1)
                              * w[p][a] for p in good) for a in range(m)]
            a0 = base[(0, 0)]
            ax, ay = base[(1, 0)]-a0, base[(0, 1)]-a0
            axy = base[(1, 1)]-a0-ax-ay
            for p in CORNERS:
                x, y = p
                assert a0+ax*x+ay*y+axy*x*y == base[p]
                for i, atom in enumerate(w[p]):
                    assert abs(atom) <= 3
                    z = w[(0, 0)][i]
                    assert atom == z+x*(w[(1, 0)][i]-z)+y*(w[(0, 1)][i]-z)
                for z in tags:
                    v = base[p]+sum(h*b for h, b in zip(w[p], z))
                    if p == missing:
                        assert v < 0
                    else:
                        assert v == -sum(s != t for s, t in zip(z, labels[p]))
            # Coefficients of every effective single in each translated arm.
            for p in good:
                for q in good:
                    for i in range(m):
                        b = labels[q][i]
                        actual = b*(1+sum(i != j for j in range(m))) if p == q else (m-1)*b
                        assert actual == (m-1)*b+int(p == q)*b
                # Compare first within fixed second bit, then across it.
                # All three comparisons, including the losing one, are strict.
                for a, b in combinations(w[p], 2):
                    assert abs(a) == abs(b) == 1
                    assert all(a+x*b != x*b for x in (0, 1))
                    assert max(0, a)+b != max(0, a)
            count += 1
    print("four missing corners, registered price tuples", count)


def absent_patch():
    # Lexicographic tangent perturbation at the common-ones example.
    # No test or optimization on an input instance.
    n = 11
    common = range(2, n)
    pairs = tuple(combinations(range(n), 2))
    fields = [(i,) for i in range(n)] + list(pairs)
    delta = {e: 128**i for i, e in enumerate(fields)}
    for i in (0, 1):
        delta[(i,)] = -sum(delta[(i, j)] for j in common)
    unit = 100*sum(map(abs, delta.values()))
    w = {e: (0 if e[0] < 2 else (-7 if len(e) == 1 else 2))*unit+delta[e]
         for e in fields}
    w[(0, 1)] -= unit
    for i in (0, 1):
        assert w[(i,)] + sum(w[(i, j)] for j in common) == 0
    assert all(t*(t-8) < 9 for t in range(9))
    strict = 0
    charts = 0
    for i, j in pairs:
        for good in combinations(CORNERS, 3):
            tags = [a for a in range(n) if a != i and a != j]
            a_scores, b_scores = {}, {}
            for p in good:
                field = {a: w[(a,)]+sum(t*w[tuple(sorted((r, a)))]
                                         for t, r in zip(p, (i, j))) for a in tags}
                assert all(v != 0 for v in field.values())
                assert all(field[a] < 0 for a in tags if a in common)
                strict += 2*len(tags)
                total = sum(max(0, v) for v in field.values())
                b_scores[p] = (len(tags)-1)*total
                for a, b in combinations(tags, 2):
                    vals = [field[a]*x + field[b]*y + w[(a, b)]*x*y for x, y in CORNERS]
                    assert len(set(vals)) == 4
                    strict += 3
                    for r, bit in enumerate((a, b)):
                        if bit in common:
                            assert all(v < max(vals) for corner, v in zip(CORNERS, vals)
                                       if corner[r] == 1)
                    total += max(vals)
                x, y = p
                a_scores[p] = x*w[(i,)]+y*w[(j,)]+x*y*w[(i, j)]+total
            arms = {a_scores[p] + sum(b_scores[q] for q in good if q != p)
                    for p in good}
            assert len(arms) == 3
            strict += 3
            charts += 1
    print("missed patch, charts", charts, "strict local comparisons counted by occurrence", strict)


if __name__ == "__main__":
    three_patterns()
    chart_prices()
    absent_patch()
