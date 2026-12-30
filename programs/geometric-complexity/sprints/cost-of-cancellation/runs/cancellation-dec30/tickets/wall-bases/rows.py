"""Exact small checks for tagged rows, mixed presentations and cone restriction."""
from itertools import combinations, permutations, product
from math import comb, factorial


def bits(n):
    return product((0, 1), repeat=n)


def dot(x, y):
    assert len(x) == len(y)
    return sum(a * b for a, b in zip(x, y))


def add(x, y):
    assert len(x) == len(y)
    return tuple(a + b for a, b in zip(x, y))


def row(x):
    k = sum(x)
    code = tuple((k >> j) & 1 for j in range(len(x).bit_length()))
    return x + code[1:] + tuple(a*b for a, b in combinations(code, 2))


def rank_mod_101(vectors):
    # A full minor mod 101 witnesses the real lower bound.
    pivots = {}
    for word in vectors:
        v = list(word)
        for i in sorted(pivots):
            v = [(a - v[i]*b) % 101 for a, b in zip(v, pivots[i])]
        if any(v):
            i = next(j for j, a in enumerate(v) if a)
            pivots[i] = [(a * pow(v[i], -1, 101)) % 101 for a in v]
    return len(pivots)


def tags():
    for v, w, p in bits(3):
        penalty = v*w - 2*v*p - 2*w*p + 3*p
        assert penalty >= 0 and (penalty == 0) == (p == v*w)
    modes = []
    for y in bits(3):
        for z in bits(3):
            penalty = (sum(y)-1)**2 + (sum(z)-1)**2
            penalty += sum(y[i]*z[j] for i in range(3) for j in range(i+1))
            if not penalty:
                modes.append((y, z))
    assert len(modes) == 3
    positions = [(i, j, b) for i, j in combinations(range(3), 2) for b in range(3)]
    points = set()
    tested = 0
    for y, z in modes:
        for x in product(list(bits(3)), repeat=3):
            sizes = list(map(sum, x))
            for u in product(range(4), repeat=3):
                tested += 1
                if any((sizes[i] - y[i] - u[i])**2 + (1-z[i])*u[i] for i in range(3)):
                    continue
                tags = tuple(x[i][b]*z[j] for i, j, b in positions)
                assert sum(tags) == 1
                value = []
                for idx, (i, j, b) in enumerate(positions):
                    data = x[j] + (u[j] // 2, int(u[j] == 3))
                    image = tuple(x[i][b]*v for v in data)
                    assert image == (row(x[j]) if tags[idx] else (0,)*5)
                    value.extend(image)
                points.add((1,) + tags[:-1] + tuple(value))
    assert len(points) == 72
    assert rank_mod_101(points) == 54
    print("penalty tests", tested, "tagged generators", len(points), "affine dimension", 53)


def orders(m):
    generators = list(bits(m))
    seen = set()
    for order in permutations(range(m)):
        score = [sum(x)**2 - sum((2*j+1)*x[i] for j, i in enumerate(order)) for x in generators]
        tied = tuple(x for x, s in zip(generators, score) if not s)
        assert max(score) == 0 and len(tied) == m+1
        assert all(not any(x[i] for i in order[sum(x):]) for x in tied)
        seen.add(tied)
    assert len(seen) == factorial(m)
    print("distinct prefix faces for m =", m, len(seen))


def triangular():
    # Symbolic wires on five price inputs, three compare-exchanges, three
    # updates of the best size and one final positive part.
    var = [tuple(int(i == j) for i in range(12)) for j in range(12)]
    zero = (0,)*12
    forms = []

    def maximum(x, y):
        forms.append(tuple(a-b for a, b in zip(x, y)))
        return add(y, var[4 + len(forms)])

    data = var[:3]
    for i, j in ((0, 1), (1, 2), (0, 1)):
        top = maximum(data[i], data[j])
        total = add(data[i], data[j])
        data[i], data[j] = top, tuple(a-b for a, b in zip(total, top))
    score = best = zero
    for k in (1, 2, 3):
        score = add(score, data[k-1])
        fee = [zero, zero, var[3], add(var[3], var[4])][k]
        best = maximum(add(score, fee), best)
    maximum(best, zero)
    assert len(forms) == 7
    columns = [tuple(f[5+i] for f in forms) for i in range(7)]
    bound, beta = [0]*6 + [2], [0]*7
    for i in reversed(range(6)):
        total = dot(tuple(map(abs, columns[i])), bound)
        beta[i], bound[i] = 1+total, 1+2*total
    # Use doubled values at masses 0, 1/2 and 1.
    endpoints = {}
    for mass in (0, 1, 2):
        for branch in bits(7):
            p = [0]*7
            for i in reversed(range(7)):
                width = 2+mass if i == 6 else 2*beta[i] + dot(columns[i], p)
                assert 2 <= width <= 2 * bound[i]
                p[i] = width * branch[i]
            endpoints[mass, branch] = tuple(sum(p[j]*forms[j][i] for j in range(7)) for i in range(5))
    comparisons = ties = 0
    for w in product(range(-1, 2), repeat=5):
        r = [0]*7
        z = []
        for i, form in enumerate(forms):
            z.append(dot(form, w + tuple(r)))
            r[i] = max(0, z[i])
        assert r[-1] == max(dot(w, row(x)) for x in bits(3))
        for mass in (0, 1, 2):
            predicted = 2*dot(r, beta) + (2+mass)*r[-1]
            count = 0
            for branch in bits(7):
                value = dot(w, endpoints[mass, branch])
                sign_rule = all(not gap or choice == int(gap > 0) for gap, choice in zip(z, branch))
                assert value <= predicted and (value == predicted) == sign_rule
                count += int(sign_rule)
                comparisons += 1
            assert count
            ties += int(count > 1)
    print("width endpoint tests", comparisons, "price-mass cases with ties", ties)

    # Mass zero is the common summand. Different strict orders must have
    # disjoint winning output sets, including any ties in the later stages.
    winners = []
    for order in permutations((1, 2, 3)):
        scores = {v: dot(order + (0, 0), v) for (m, _), v in endpoints.items() if m == 0}
        top = max(scores.values())
        winners.append({v for v, score in scores.items() if score == top})
    assert all(a.isdisjoint(b) for a, b in combinations(winners, 2))
    print("disjoint strict-order pairs", comb(len(winners), 2))


def restriction():
    # Drop the fourth and fifth coordinates after exposing the fifth.
    # The two negative winners visible on the projected wall each have
    # hidden fourth-coordinate ties and a fiber parallel to the edge.
    p = list(bits(5))
    q = [(x, y, z, t, 0) for x, t in bits(2) for y, z in ((0, 0), (1, 0), (0, 1))]
    points = {add(x, y) for x in p for y in q}
    top = {x for x in points if x[4] == 1}
    image = {x[:3] for x in top}

    def face(vertices, w):
        scores = {x: dot(x, w) for x in vertices}
        maximum = max(scores.values())
        return {x for x, score in scores.items() if score == maximum}

    checked = 0
    for j, k in ((2, 1), (1, 2)):
        f = face(points, (0, j, k, 1, 5))
        projected = face(image, (0, j, k))
        assert {x[:3] for x in f} == projected and len({x[0] for x in f}) > 1
        for w in product(range(-2, 3), repeat=3):
            left = projected <= face(image, w)
            right = f <= face(points, w + (0, 100))
            assert left == right
            checked += 1
    print("cone pullbacks including ties", checked)


if __name__ == "__main__":
    tags()
    orders(3)
    orders(7)
    triangular()
    restriction()
