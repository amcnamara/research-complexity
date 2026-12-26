"""Finite checks for the Index argument. Run with Python 3.12+ and assertions on."""

from itertools import combinations, product
from math import comb, prod


def prefixes(p):
    # A clause is represented by its falsifying partial assignment.
    a, b = p - 1, 2 * p - 1
    edges = list(product(range(a), range(b)))
    variables = [(e,) for e in edges]  # expansion after prefix substitution
    labels, terms = [], []
    for side, length in enumerate((a, b)):
        sign = 2 * side - 1
        for v in range(length):
            ids = [i for i, e in enumerate(edges) if e[side] == v]
            for i, x in enumerate(ids):
                s = len(variables)
                variables.append(tuple(edges[j] for j in ids[: i + 1]))
                local = [{x: 1, s: 0}, {s: 1, x: 0}]
                if i:
                    local[1][s - 1] = 0
                    local.extend([{s - 1: 1, s: 0}, {s - 1: 1, x: 1}])
                labels.extend(local)
                for last, chosen, cur in product(
                    range(2 if i else 1), range(2), range(2)
                ):
                    bits = {x: chosen, s: cur}
                    if i:
                        bits[s - 1] = last
                    error = cur - last - chosen
                    assert bool(error) == any(c.items() <= bits.items() for c in local)
                    if error:
                        terms.append((sign * error, bits))
            labels.append({s: 0})
            terms.append((sign, {s: 0}))
    n = len(variables)
    assert n == 3 * a * b and len(labels) == 8 * a * b - a - b
    assert len(terms) < 10 * a * b and max(abs(c) for c, _ in terms) <= 2

    # Check all coefficients of the scaled identity after expanding complements.
    coefficients = {}
    for c, cube in terms:
        for pattern in product((0, 1), repeat=len(cube)):
            if any(bit < val for bit, val in zip(pattern, cube.values())):
                continue
            key = tuple(sorted(i for i, bit in zip(cube, pattern) if bit))
            value = c * (-1) ** (len(key) - sum(cube.values()))
            coefficients[key] = coefficients.get(key, 0) + value
    assert {s: c for s, c in coefficients.items() if c} == {(): p}

    # Low-degree moment functional on prefix monomials.
    weights = [1]
    for j in range(p - 1):
        weights.append(weights[-1] * pow(-1 - j, -1, p) % p)

    def moment(coords):
        value = 0
        for word in product(*(variables[i] for i in coords)):
            matching = set(word)
            if all(len({e[j] for e in matching}) == len(matching) for j in (0, 1)):
                value += weights[len(matching)]
        return value % p

    assert moment(()) == 1
    tested = 0
    for cube in labels:
        zeros = [i for i in cube if cube[i] == 0]
        ones = [i for i in cube if cube[i] == 1]
        # Outside positive monomials span all outside literals of the same degree.
        for k in range(min(2, p - len(cube))):
            for extra in combinations(set(range(n)) - cube.keys(), k):
                value = sum(
                    (-1) ** r * moment((*ones, *extra, *subset))
                    for r in range(len(zeros) + 1)
                    for subset in combinations(zeros, r)
                )
                assert value % p == 0
                tested += 1
    assert (64 * p) ** p > 2**p * comb(n, p)
    print(
        "prefix",
        p,
        "variables, labels, terms, moment tests",
        n,
        len(labels),
        len(terms),
        tested,
    )


def ordering(n):
    edges = list(combinations(range(n), 2))
    outside = [i for i, e in enumerate(edges) if 0 not in e]
    total = 0
    for z in product((0, 1), repeat=len(edges)):

        def wins(i, j):
            e = min(i, j), max(i, j)
            return z[edges.index(e)] == (i < j)

        star = all(wins(0, j) for j in range(1, n))
        h = prod(z) - prod(z[i] for i in outside)
        assert not star or h == 0
        if h:
            assert any(not wins(i, j) for i, j in edges if i == 0)
        total += (-1) ** (len(edges) - sum(z)) * h
    assert total == 1
    rivals = [[e for e in edges if i in e] for i in range(1, n)]
    rivals += [list(combinations(triple, 2)) for triple in combinations(range(n), 3)]
    assert all(any(0 not in e for e in label) for label in rivals)
    print("ordering", n, "full coefficient", total)


def endpoints(n):
    # Each pair of arrays proposes a successor and a predecessor at every vertex.
    cases = 0
    for word in product(range(n), repeat=2 * n):
        succ, pred = word[:n], word[n:]
        weights = []
        for i in range(n):
            incoming = succ[pred[i]] == i
            outgoing = pred[succ[i]] == i
            eligible = (
                (incoming or not outgoing) if i == 0 else (not incoming or not outgoing)
            )
            weight = int(i == 0) + incoming - outgoing
            assert not weight or eligible
            weights.append(weight)
        assert sum(weights) == 1
        cases += 1
    print("endpoint proposal pairs", n, cases)


def balanced_slice(m):
    rows = range(m)
    words = [
        tuple(1 if i in positives else -1 for i in rows)
        for positives in combinations(rows, m // 2)
    ]
    assert all(sum(word) == 0 for word in words)
    for i in rows:
        assert sum(word[i] for word in words) == 0
        for j in rows:
            dot = sum(word[i] * word[j] for word in words)
            assert (m - 1) * dot == (m * (i == j) - 1) * len(words)
    for k in range(1, m + 1):
        forced = sum(all(x == 1 for x in word[:k]) for word in words)
        assert 2 * k * forced <= len(words)
    print("balanced alphabet, tables", m, len(words))


def two_blocks():
    # Test all products of sides of a rectangle on two balanced m=4 blocks.
    # One forced sign. Up to relabelling the first Alice projection is
    # {0} or {0,1}. Bob's first table is forced on that projection.
    # For k=1 Bob may choose any of 18 column pairs. Find the maximum of
    # each linear functional directly by retaining its positive entries.
    words = [w for w in product((-1, 1), repeat=4) if not sum(w)]
    total = 0
    for k in (1, 2):
        rows = list(product(range(k), range(4)))
        columns = [(u, v) for u in words if sum(u[:k]) == k for v in words]
        for active in product((0, 1), repeat=len(rows)):
            if any(
                not any(b for b, (i, _) in zip(active, rows) if i == j)
                for j in range(k)
            ):
                continue
            total += 1
            # Constant + sqrt(3) times either sign of the free Walsh component.
            for sign in (-1, 1):
                a = b = 0
                for _, v in columns:
                    c = sum(active)
                    d = sign * sum(
                        weight * v[j] for weight, (_, j) in zip(active, rows)
                    )
                    if d >= 0 or c * c > 3 * d * d:
                        a += c
                        b += d
                # Divide by total pairs and condition on the forced sign.
                # The projection of a unit term must cost at most 1/4.
                limit = (4 * len(words)) ** 2 // 8
                assert a <= limit
                assert b <= 0 or (limit - a) ** 2 >= 3 * b * b
    print("two-block Alice sides modulo forced-address relabelling", total)


def sign_expansion(length):
    words = list(product((-1, 1), repeat=length))
    numerator = sum(abs(sum(word)) for word in words)
    assert 3 * numerator**2 >= length * len(words) ** 2
    for col in words:
        totals = [0] * length
        for word in words:
            side = 1 if sum(x * y for x, y in zip(word, col)) >= 0 else -1
            for i, s in enumerate(word):
                totals[i] += side * s
        assert all(length * t == numerator * v for t, v in zip(totals, col))
    print("sign expansion length, columns", length, len(words))


def fixed_alphabet(w):
    rows = list(product(range(4), repeat=w))

    # Clear 2^w in the tensor of J/2 - I. Its squared row norm is 4^w.
    def witness(a, b):
        return prod(1 - 2 * (x == y) for x, y in zip(a, b))

    origin = rows[0]
    for a in rows:
        assert sum(witness(a, b) * witness(origin, b) for b in rows) == 4**w * (
            a == origin
        )
    value = sum(
        witness(a, b) for a in rows for b in rows if any(x == y for x, y in zip(a, b))
    )
    assert value == 4**w * (2**w - 3**w)
    print("tensor order, scaled pairing", len(rows), value)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for prime in (2, 3, 5):
        prefixes(prime)
    for size in range(3, 7):
        ordering(size)
    for size in range(1, 4):
        endpoints(size)
    for m in (2, 4, 6, 8, 10):
        balanced_slice(m)
    two_blocks()
    for size in (1, 4, 5, 8):
        sign_expansion(size)
    for w in (2, 3, 4):
        fixed_alphabet(w)
