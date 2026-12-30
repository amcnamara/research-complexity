"""Finite tie tests on the ordered comparison and independent switches."""

from itertools import combinations, permutations, product


def pair_indices(n):
    return list(combinations(range(n), 2))


def generator(word):
    return word + tuple(word[i] * word[j] for i, j in pair_indices(len(word)))


def control(t, m):
    n = t + m
    pairs = pair_indices(n)
    for word in product((0, 1), repeat=n):
        s = sum(word[:t])
        candidates = []
        for i, j in pairs:
            if s != 1:
                vals = (0, 1)
            elif i < t:
                vals = (word[i] * word[j],)
            else:
                vals = range(1 + min(word[i], word[j]))
            candidates.append(vals)
        for z in product(*candidates):
            if sum(z[k] for k, (_, j) in enumerate(pairs) if j < t) == s * (s - 1) // 2:
                yield word + z


def price(t, m, menu):
    p = m * m + 1
    linear = (p,) * t + (1,) * m
    terms = []
    for i, j in pair_indices(t + m):
        if j < t:
            c = -2 * p
        elif i < t:
            c = -2 * menu[i].index(j - t) - 1
        else:
            c = 2
        terms.append(c)
    return linear + tuple(terms)


def prefix(t, m):
    vertices = set(control(t, m))
    target = {generator(x) for x in product((0, 1), repeat=t + m)}
    assert target < vertices
    seen = set()
    contacts = 0
    for orders in product(permutations(range(m)), repeat=t):
        w = price(t, m, orders)
        p = 1 + m * m
        winners = set()
        at_boundary = set()
        for vertex in vertices:
            val = sum(a * b for a, b in zip(w, vertex, strict=True))
            assert val <= p
            if val == p:
                winners.add(vertex)
            if t >= 2:
                # First pair coordinate is y_1*y_2.
                bonus = vertex[t + m]
                assert val + bonus <= p
                if val + bonus == p:
                    at_boundary.add(vertex)
        assert winners <= target
        assert len(winners) == t * (m + 1)
        for i, order in enumerate(orders):
            selectors = tuple(int(j == i) for j in range(t))
            for size in range(m + 1):
                x = tuple(int(j in order[:size]) for j in range(m))
                assert generator(selectors + x) in winners
        assert frozenset(winners) not in seen
        seen.add(frozenset(winners))
        if t >= 2:
            assert at_boundary & target == winners
            assert at_boundary - target
            contacts += len(at_boundary - target)
    return len(target), len(vertices), len(seen), contacts


def switches(d):
    # Each switch is one of two perfect matchings of a four-cycle.
    points = {
        a: tuple((d + 1) * bit - sum(a) for bit in a) for a in product((0, 1), repeat=d)
    }
    tests = 0
    for w in points:
        if not any(w):
            continue
        scores = {
            a: sum(c * x for c, x in zip(w, p, strict=True)) for a, p in points.items()
        }
        assert all(scores[w] > value for a, value in scores.items() if a != w)
        tests += 1
    return tests


if __name__ == "__main__":
    for shape in ((2, 2), (2, 3), (3, 2), (1, 3)):
        print(shape, "true, control, faces, extra boundary winners", prefix(*shape))
    print("nonempty switch probes", switches(7))
