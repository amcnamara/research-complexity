"""Structural checks of the stated tight-set, coefficient and row-count identities."""

from itertools import combinations, permutations, product
from math import comb, factorial, gcd


def subsets(n):
    for bits in product((0, 1), repeat=n):
        yield frozenset(i for i, bit in enumerate(bits) if bit)


def allowed(v, p):
    """Zero-based labels and positions for the auxiliary coordinates."""
    return p < 3 or v <= p <= v + 3


def triple_check():
    tests = 0
    for m in range(3, 11):
        for a, b, c in permutations(range(m), 3):
            tail = tuple(i for i in range(m) if i not in (a, b, c))
            terms = {}
            pred = [0] * m
            for perm in permutations((a, b, c)):
                order = perm + tail
                p = [(a, b, c).index(i) for i in perm]
                sign = (-1) ** sum(p[i] > p[j] for i, j in combinations(range(3), 2))
                for pos, v in enumerate(order):
                    assert allowed(v, pos)
                    terms[v, pos] = terms.get((v, pos), 0) + sign
                for v in order[: order.index(a)]:
                    pred[v] += sign
            assert not any(terms.values())
            assert pred == [int(i == c) - int(i == b) for i in range(m)]
            tests += 1
    print("signed six-order tests", tests)


def reading_rank(patterns, degree=2):
    """Exact rank of readings up to the indicated degree on supplied patterns.

    Integer row operations, with common factors canceled after elimination.
    This only checks affine spans of the given finite sets.
    """
    basis = {}
    for labels in patterns:
        row = {term: 1 for size in range(degree + 1) for term in combinations(sorted(labels), size)}
        while row:
            pivot = min(row, key=lambda t: (len(t), t))
            if pivot not in basis:
                basis[pivot] = row
                break
            old = basis[pivot]
            a, b = old[pivot], row[pivot]
            diff = {u: a * row.get(u, 0) - b * old.get(u, 0) for u in row.keys() | old.keys()}
            g = gcd(*diff.values())
            row = {u: v // g for u, v in diff.items() if v}
    return len(basis)


def prefix_part(m, auxiliary):
    # Two ordinary modes and the legal sparse permutation modes.
    orders = [((i,), order) for i, order in enumerate((tuple(range(m)), tuple(reversed(range(m)))))]
    if auxiliary:
        for order in permutations(range(m)):
            if all(allowed(v, j) for j, v in enumerate(order)):
                labels = (2,) + tuple(3 + v * m + j for j, v in enumerate(order))
                orders.append((labels, order))
    full, tied = [], []
    for mode, order in orders:
        for xs in subsets(m):
            labels = mode + tuple(100 + i for i in xs)
            full.append(labels)
            deficit = sum(2 * order.index(i) + 1 for i in xs) - len(xs) ** 2
            match = xs == frozenset(order[: len(xs)])
            assert deficit >= 0 and (deficit == 0) == match
            if match:
                tied.append(labels)
    return full, tied


def second_part(k, A, detached):
    full, tied = [], []
    for i, j, vs in product(range(2), range(2), subsets(k)):
        x = 300 if detached else 100
        labels = (400,) + (x,) * i + (x + 1,) * j + tuple(200 + v for v in vs)
        t = i + 1 - j + len(vs & A)
        J = (t - 1) * (t - 2)
        assert J >= 0 and (J == 0) == (t in (1, 2))
        full.append(labels)
        if t in (1, 2):
            tied.append(labels)
    return full, tied


def codimensions():
    for m in (3, 4, 5):
        basic, tight = prefix_part(m, False)
        simple_drop = reading_rank(basic) - reading_rank(tight)
        assert simple_drop == comb(m, 2)
        base, winners = prefix_part(m, True)
        r, t = reading_rank(base), reading_rank(winners)
        assert r == t + 1
        print("payload", m, "ordinary drop", simple_drop, "auxiliary ranks", r, t)
        for k in (3, 6):
            A = frozenset(range(k // 3))
            second, good = second_part(k, A, False)
            detached, separate = second_part(k, A, True)
            assert reading_rank(second) == reading_rank(good) + 1
            linked = reading_rank(base + second) - reading_rank(winners + good)
            unlinked = reading_rank(base + detached) - reading_rank(winners + separate)
            assert (linked, unlinked) == (1, 2)
            print("payload and subset labels", m, k, "linked and detached drops", linked, unlinked)


def marked_edges():
    checks = 0
    for m in range(3, 11):
        labels = list(map(frozenset, combinations(range(m-1), (m-1) // 2)))
        for marker, probe in product(labels, repeat=2):
            order = sorted(marker) + [m-1] + sorted(set(range(m-1)) - marker)
            for endpoint in (probe, probe | {m-1}):
                slack = sum(2 * order.index(i) + 1 for i in endpoint) - len(endpoint) ** 2
                assert slack >= 0 and (slack == 0) == (marker == probe)
                checks += 1
    print("marked endpoint tests", checks)


def rectangles():
    # For each row subset check the largest allowed column set by inclusion.
    # All its subrectangles inherit the disjoint-entry bound.
    k = 6
    rows = list(map(frozenset, combinations(range(k), k // 3)))
    cols = list(subsets(k))
    disjoint = [sum(1 << i for i, B in enumerate(cols) if not A & B) for A in rows]
    allowed_sets = [sum(1 << i for i, B in enumerate(cols) if len(A & B) not in (1, 2))
                    for A in rows]
    active = 0
    for I in subsets(len(rows)):
        permitted = (1 << len(cols)) - 1
        for i in I:
            permitted &= allowed_sets[i]
        assert sum((disjoint[i] & permitted).bit_count() for i in I) <= 2**k
        active += 1
    print("row subsets for two-level rectangles", active)


def tagged_facets():
    # Castillo and Ferroni, section 3. Fixed allowed zero-based tag choices.
    regular = ((), (0,), (0, 1, 2), (0, 1, 2, 3), (0, 3, 4), (0, 1, 3, 5))
    for m in (4, 5):
        weights = (1, 1, 1, 3, 6, 10)[:m + 1]
        assert sum(weights[:-1]) < m * (m + 1) // 2 <= sum(weights)
        vertices = {}
        classes = set()
        for S in subsets(m):
            k = len(S)
            height = k * (k + 1) // 2
            tags = [regular[k]] + [(j,) for j in range(1, len(weights)) if weights[j] == height]
            for tag in tags:
                assert sum(weights[j] for j in tag) == height
                classes.add((k, tag))
                labels = tuple(sorted(S)) + tuple(m + j for j in tag)
                vertices[labels] = S, height
        d = m + len(weights)
        assert len(classes) == d and reading_rank(vertices, degree=1) == d + 1
        counts = dict.fromkeys(vertices, 0)
        traces = set()
        for order in permutations(range(m)):
            tied = []
            for labels, (S, height) in vertices.items():
                slack = sum(1 + order.index(i) for i in S) - height
                assert slack >= 0 and (slack == 0) == (S == frozenset(order[:len(S)]))
                if slack == 0:
                    counts[labels] += 1
                    tied.append(labels)
            assert reading_rank(tied, degree=1) == len(tied) == d
            traces.add(frozenset(tied))
        assert len(traces) == factorial(m)
        for labels, (S, _) in vertices.items():
            assert counts[labels] == factorial(len(S)) * factorial(m - len(S))
        print("tagged block dimension", d, "verified facets", len(traces), "vertices", len(counts))


if __name__ == "__main__":
    triple_check()
    codimensions()
    marked_edges()
    rectangles()
    tagged_facets()
