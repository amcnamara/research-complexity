"""Integer incidence and actual local sign tests on specified face lists."""

from itertools import combinations, product


def sign(d):
    return (-1)**d


def simplex(d):
    return {frozenset(a): k - 1 for k in range(1, d + 2)
            for a in combinations(range(d + 1), k)}


def polygon(m):
    return {frozenset(range(m)): 2,
            **{frozenset([k]): 0 for k in range(m)},
            **{frozenset([k, (k + 1) % m]): 1 for k in range(m)}}


def cartesian(p, q):
    return {frozenset(product(a, b)): p[a] + q[b] for a in p for b in q}


def octahedron():
    # Opposite vertices are i and -i. Proper faces use no opposite pair.
    return {frozenset([-3, -2, -1, 1, 2, 3]): 3,
            **{frozenset(t for t in a if t): sum(t != 0 for t in a) - 1
               for a in product(*[(-i, 0, i) for i in range(1, 4)]) if any(a)}}


def inverse_checks(p, simple=True):
    # The two faces have join P exactly when they share no containing facet.
    whole = frozenset().union(*p)
    d, n = p[whole], len(p)
    facets = [h for h in p if p[h] == d - 1]
    above = {g: {j for j, h in enumerate(facets) if g <= h} for g in p}
    join = {h: [g for g in p if above[g].isdisjoint(above[h])] for h in p}
    # Test the product J times the proposed inverse, including every column.
    for h, row in join.items():
        for l in p:
            test = sum(sign(d + p[g] + p[l]) for g in row if g & l)
            assert test == int(h == l)
    # The top-deletion vector uses denominator n.
    w = {g: sign(p[g]) * (n - sum(bool(h & g) for h in p)) for g in p}
    assert [g for g in p if not w[g]] == [whole]
    for h in p:
        assert sum(w[g] for g in join[h]) - n * (h == whole) == -sign(d + p[h])
    cases = 0
    if simple:
        for z in p:
            if p[z] != 0:
                continue
            active = sorted(above[z])
            assert len(active) == d
            for directions in product((-1, 0, 1), repeat=d):
                # Only strict outward displacements violate closed conditions.
                bad = {j for j, t in zip(active, directions) if t > 0}
                h = whole.intersection(*(facets[j] for j in bad))
                assert above[h] == bad
                test = sum(w[g] for g in p if bad.isdisjoint(above[g]))
                assert test - n * (not bad) == -sign(d + p[h])
                cases += 1
    return n**2, cases


def refinement(c, q, pi):
    # Verify (9) and (10) on every coordinate deviation vector.
    whole = frozenset().union(*c)
    assert set(pi.values()) == set(q)
    for l in c:
        for g in q:
            assert sum(sign(c[b]) for b in c if b <= l and pi[b] == g) == (
                sign(q[g]) if g <= pi[l] else 0)
    for g in q:
        # A cone intersection is nonzero iff some containing facet of
        # the target face maps to a face containing g.
        e = {h: int(not any(h <= a and g <= pi[a] for a in c if c[a] == c[whole]-1))
             for h in c}
        for l in c:
            actual = sign(q[pi[l]] + c[whole]) * sum(
                sign(c[h]) * e[h] for h in c if h & l)
            assert actual == int(g == pi[l])
    return len(c) * len(q)


def main():
    lists = [simplex(d) for d in range(7)] + [polygon(m) for m in range(3, 26)]
    lists += [cartesian(polygon(m), simplex(1)) for m in (3, 4, 5, 8)]
    outputs = [inverse_checks(p) for p in lists] + [inverse_checks(octahedron(), False)]
    print(len(outputs), "face lists,", sum(t for t, _ in outputs), "inverse entries,",
          sum(t for _, t in outputs), "local sign patterns")
    tests = 0
    for m in range(3, 13):
        q = polygon(m)
        c = cartesian(q, simplex(1))
        tests += refinement(c, q, {h: frozenset(i for i, _ in h) for h in c})
    # The difference body of a triangle has these six vertices in cyclic order.
    pairs = [(0, 1), (0, 2), (1, 2), (1, 0), (2, 0), (2, 1)]
    c = polygon(6)
    tests += refinement(c, simplex(2), {h: frozenset(pairs[i][0] for i in h) for h in c})
    print(tests, "face pairs under proper refinements")


if __name__ == "__main__":
    main()
