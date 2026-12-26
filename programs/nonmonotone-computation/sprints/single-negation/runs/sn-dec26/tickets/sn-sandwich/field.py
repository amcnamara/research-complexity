"""Finite checks for explicit.md, separation.md and moment.md.

Use smaller parameters to test identities, independently of asymptotic sizes.
All arithmetic is exact. Run with Python 3.12 or newer, assertions enabled.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def check_supports():
    q, k = 13, 3
    slots = range(k**2, q)
    classes = [range(i*k, i*k + k) for i in range(k)]
    pairs = list(combinations(classes, 2))
    edge_list = [e for pair in pairs for e in product(*pair)]
    edges = {e: 1 << j for j, e in enumerate(edge_list)}
    labels = {(i, v): 1 << (len(edges) + q*(i-k*k) + v)
              for i in slots for v in range(q)}
    rows = [sum(edges[e] for e in product(*pair)) for pair in pairs]
    cliques = [sum(edges[e] for e in combinations(transversal, 2))
               for transversal in product(*classes)]
    edge_mask, marker_mask = sum(edges.values()), sum(labels.values())
    universe = edge_mask | marker_mask
    supports = {}
    marker_tests = 0
    for a, b in product(range(q), repeat=2):
        values = [(a + b*i) % q for i in range(q)]
        colors = [v % (k-1) for v in values]
        data = sum(bit for (i, j), bit in edges.items() if colors[i] != colors[j])
        markers = sum(labels[i, values[i]] for i in slots)
        y = supports[a, b] = data | markers
        assert not any(c & y == c for c in cliques)

    # Fix the selector to one. Projection to these labels loses no obligations.
    def fits(s):
        return [p for p, y in supports.items() if s & ~y == 0]

    bases = []
    missed = 0
    for i, j in combinations(slots, 2):
        for u, v in product(range(q), repeat=2):
            base = labels[i, u] | labels[j, v]
            b = (v-u) * pow(j-i, -1, q) % q
            p = ((u-b*i) % q, b)
            assert fits(base) == [p]
            marker_tests += 1
            bases.append((base, p))
            for clique in cliques:
                # Every miss can use its own proof twice.
                assert not fits(clique | base)
                missed += 1

    choices = [sum(es) for es in product(*(tuple(bits(row)) for row in rows))]
    exterior_count = settled = 0
    for base, p in bases:
        y = supports[p]
        for data in choices:
            outside = base | data
            # For each possible D in the other branch, compare the actual
            # fit list with the list obtained using just one interpolation.
            miss = fits(outside)
            assert miss == ([] if outside & ~y else [p])
            exterior_count += 1
            settled += not miss

    # On every excluded word with D true, use a first complete proof and
    # extend by each single missing label. The second proof must be able
    # to include this label and break the first proof's unique fit.
    extensions = ready = 0
    for p, y in supports.items():
        if not all(y & row for row in rows):
            continue
        ready += 1
        first = next(base for base, coeff in bases if coeff == p)
        first |= next(c for c in choices if c & ~y == 0)
        assert fits(first) == [p]
        for label in bits(universe & ~y):
            x = y | label
            second_markers = next(base for base, _ in bases
                                  if not (base & ~x) and not (label & marker_mask & ~base))
            second_data = next(c for c in choices
                               if not (c & ~x) and not (label & edge_mask & ~c))
            second = second_markers | second_data
            assert second & label and not second & ~x
            assert not fits(first | second) and not fits(x)
            extensions += 1
    assert 0 < ready < len(supports)
    print("bases, missed positives, excluded tests, with D", marker_tests, missed,
          len(supports), ready)
    print("exteriors, settled, single-label extensions", exterior_count, settled, extensions)


def check_moments():
    q = 7
    # Five coefficients, hence any five evaluations are uniform.
    samples = [tuple(sum(a*x**i for i, a in enumerate(coeff)) % q for x in range(q))
               for coeff in product(range(q), repeat=5)]
    restrictions = 0
    for pts in combinations(range(q), 5):
        assert len({tuple(y[i] for i in pts) for y in samples}) == q**5
        restrictions += 1
    # Fix one vertex evaluation. Terms on the other four points may share
    # vertices, specify conflicting markers, or repeat exactly.
    core = [y for y in samples if y[0] == 1]
    n = len(core)
    assert n == q**4
    rec = []
    for a, b, u, v in product((False, True), (False, True), (None, 0, 1), (None, 1, 2)):
        vertices = frozenset(i for i, keep in ((1, a), (2, b)) if keep)
        labels = frozenset((i, s) for i, s in ((3, u), (4, v)) if s is not None)
        if 0 < len(vertices) + len(labels) <= 2:
            rec.append((vertices, labels))
    points = [vs | {i for i, _ in ls} for vs, ls in rec]
    # The asymptotic 1/2 margin need not hold for arbitrary tiny
    # parameters. With four colors the joint chance is 16/49. Use six
    # colors for the estimate below, where it is 28/49.
    for colors, numerator in ((4, 16), (6, 28)):
        count = sum(len({y[i] % colors for i in range(3)}) == 3 for y in core)
        assert Fraction(count, n) == Fraction(numerator, 49)
    hit = []
    for vs, ls in rec:
        mask = sum(1 << j for j, y in enumerate(core)
                   if len({y[i] % 6 for i in vs | {0}}) == 1 + len(vs)
                   and all(y[i] == s for i, s in ls))
        assert mask.bit_count() * 2 * q**len(ls) >= n
        hit.append(mask)

    def num_centered(ids):
        # E prod_j (1_{hit_j}/p_j - 1), by exact inclusion and exclusion.
        denominator = prod(hit[i].bit_count() for i in ids)
        num = 0
        for subset in range(16):
            mask, mul = (1 << n) - 1, 1
            for j, i in enumerate(ids):
                if subset & (1 << j):
                    mask &= hit[i]
                    mul *= n
                else:
                    mul *= -hit[i].bit_count()
            num += mul * mask.bit_count()
        return Fraction(num, denominator * n)

    moments = isolated = conflicting = 0
    for ids in combinations_with_replacement(range(len(rec)), 4):
        value = num_centered(ids)
        seen = [points[i] for i in ids]
        marks = [label for i in ids for label in rec[i][1]]
        duplicate = len(marks) - len(set(marks))
        assert abs(value) <= 3**4 * q**duplicate
        if any(all(i == j or not x & y for j, y in enumerate(seen))
               for i, x in enumerate(seen)):
            assert value == 0
            isolated += 1
        else:
            assert any(sum(bool(seq[j] & set().union(*seq[:j])) for j in range(1, 4)) >= 2
                       for seq in permutations(seen))
        conflicting += len({i for i, _ in marks}) < len(set(marks))
        moments += 1
    print("five-point restrictions, centered tuples, isolated, conflicting",
          restrictions, moments, isolated, conflicting)

    # Uniform law on one vertex and one marker. It has exact spread
    # denominators 2 and 2q. Check the product bound before asymptotics
    # for every history of length below four, up to order.
    choices = list(product((1, 2), (3, 4), range(q)))
    histories = 0
    for depth in range(4):
        for history in combinations_with_replacement(choices, depth):
            vertices = {i for i, _, _ in history}
            old = {(j, v) for _, j, v in history}
            positions = Counter(j for j, _ in old)
            lhs = sum(q**int((j, v) in old) for i, j, v in choices
                      if i in vertices or j in positions)
            rhs = Fraction(3, 2)**len(vertices)
            for count in positions.values():
                rhs *= 1 + Fraction(q*count + q-count, 2*q)
            assert Fraction(lhs, len(choices)) <= rhs - 1
            histories += 1
    print("weighted touch histories", histories)


if __name__ == "__main__":
    check_supports()
    check_moments()
