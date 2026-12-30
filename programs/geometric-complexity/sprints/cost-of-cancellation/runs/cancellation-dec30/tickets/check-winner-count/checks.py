"""Exact finite tests for the two winner bounds, using only the standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def cube(d):
    return list(product((0, 1), repeat=d))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def det(a, b, c):
    return dot(cross(a, b), c)


def project(points, cols):
    return {tuple(w[j] for j in cols) for w in points}


def volume(points):
    """Full-dimensional volume in up to three bits, by boundary pyramids."""
    d = len(next(iter(points)))
    if len(points) <= d:
        return Fraction(0)
    if d < 2:
        return Fraction(1)
    if d == 2:
        return Fraction(len(points)-2, 2)
    assert d == 3
    pole = min(points)
    total = Fraction(0)
    for u, v, w in combinations(sorted(points), 3):
        normal = cross(sub(v, u), sub(w, u))
        sides = [dot(normal, sub(x, u)) for x in points]
        if min(sides) < 0 < max(sides):
            continue
        if not any(sides):
            continue
        # A plane cuts at most four cube vertices. All four triangles
        # of a quadrilateral count its area twice.
        multiplicity = 2 if sides.count(0) == 4 else 1
        total += Fraction(abs(dot(normal, sub(pole, u))), 6*multiplicity)
    return total


def height(x):
    a, b, c = x
    return 2*(a*b + 10*a*c + 100*b*c)


def cells(points):
    """Upper supporting planes of a fixed lifting of three bits."""
    winners = {}
    for group in combinations(sorted(points), 4):
        v = group[0]
        a, b, c = [sub(x, v) for x in group[1:]]
        den = det(a, b, c)
        if not den:
            continue
        rhs = [height(v) - height(x) for x in group[1:]]
        cols = list(zip(a, b, c, strict=True))
        # Cramer's rule for a tilt making the four lifted values equal.
        u = tuple(Fraction(det(*(cols[:j]+[rhs]+cols[j+1:])), den) for j in range(3))
        scores = {x: height(x)+dot(x, u) for x in points}
        if max(scores.values()) == scores[v]:
            assert {x for x in points if scores[x] == scores[v]} == set(group)
            winners[group] = (u, scores[v])
    return winners


def box_test():
    families = full = simplex_count = 0
    for length in range(1, 9):
        for family in combinations(cube(3), length):
            families += 1
            by_size = [sum(volume(project(family, cols))
                           for cols in combinations(range(3), s)) for s in range(4)]
            if by_size[3] > 0:
                full += 1
                pieces = cells(family)
                simplex_count += len(pieces)
                assert sum(volume(c) for c in pieces) == by_size[3]
            for p in range(1, 5):
                radius = 1 + p * 2**p
                thick = sum(v * radius**s for s, v in enumerate(by_size))
                assert thick >= length**p
                for i in range(3):
                    a = sum(x[i] for x in family)
                    a, b = sorted((a, length-a), reverse=True)
                    assert thick >= a**p + 2**p * a**(p-1) * b
                if by_size[3] > 0:
                    # Upper bound by the whole boxes around the chosen cells,
                    # including the contributions of every coordinate projection.
                    sums = sum(volume(project(c, cols)) * radius**s for c in pieces
                               for s in range(4) for cols in combinations(range(3), s))
                    assert thick <= sums
    print("Three-bit families, full-dimensional, top cells:", families, full, simplex_count)


def product_test():
    # The three fibers have different missing payloads. A whole fourth
    # fiber competes with them and must be excluded by one quadratic.
    payloads = set(cube(3))
    fibers = {(0, 0): payloads - {(0, 0, 0)},
              (1, 1): payloads - {(1, 1, 1)},
              (0, 1): payloads - {(0, 0, 1), (0, 1, 0)},
              (1, 0): payloads}
    chosen = list(fibers)[:3]
    choices = [cells(fibers[y]) for y in chosen]
    seen = set()
    for groups in product(*choices):
        planes = [table[g] for table, g in zip(choices, groups, strict=True)]

        def score(y, x):
            a, b, c = (dot(x, u)-h for u, h in planes)
            return height(x) + a + y[0]*(b-c) + y[1]*(c-a)

        penalty = max(abs(score(y, x)) for y in fibers for x in payloads) + 1
        values = {(y, x): score(y, x)-penalty*y[0]*(1-y[1]) for y in fibers for x in fibers[y]}
        tied = frozenset(z for z in values if values[z] == 0)
        assert max(values.values()) == 0
        assert tied == {(y, x) for y, g in zip(chosen, groups, strict=True) for x in g}
        seen.add(tied)
    a, b, c = map(len, choices)
    assert len(seen) == a*b*c > 1
    print("Common lifting, three cell counts and distinct global faces:", a, b, c, len(seen))


def independent_columns(columns):
    """Retain a basis in input order by exact elimination."""
    pivots, keep = {}, []
    for label, col in columns:
        v = list(map(Fraction, col))
        while any(v):
            pivot = next(i for i, x in enumerate(v) if x)
            if pivot not in pivots:
                keep.append(label)
                pivots[pivot] = [x/v[pivot] for x in v]
                break
            v = [x-v[pivot]*y for x, y in zip(v, pivots[pivot], strict=True)]
    return keep


def compress(words):
    d = len(words[0])
    supports = [s for r in range(d+1) for s in reversed(list(combinations(range(d), r)))]
    retained = independent_columns((s, [int(all(w[j] for j in s)) for w in words])
                                   for s in supports)
    assert len(retained) == len(words)
    assert all(tuple(u for u in s if u != j) in retained for s in retained for j in s)
    dimension = sum(0 < len(s) < 3 for s in retained)
    labels = {s[0] for s in retained if len(s) == 1}
    edges = {s for s in retained if len(s) == 2}
    rest = set(retained) - {()}
    choices = []
    while labels:
        neighbors = {i: {j for j in labels-{i} if tuple(sorted((i, j))) in edges}
                     for i in labels}
        i = min(labels, key=lambda x: (len(neighbors[x]), x))
        group = {s for s in rest if i in s}
        cols = neighbors[i] | {i}
        assert (len(cols)-1)**2 <= 2*dimension
        assert all(set(s) <= cols for s in group)
        choices.append((len(group), sorted(cols)))
        rest -= group
        labels.remove(i)
    size, cols = max(choices)
    result = project(words, cols)
    assert len(result) >= size and size*dimension >= len(words)-1
    return sorted(result)


def split_test(words):
    """Find the minority fibers and check the suffix penalty off the path."""
    d = len(words[0])
    t = (len(words).bit_length()-1)//2
    remaining = words
    selectors, base, groups = [], [], []
    for _ in range(t):
        sizes = [sum(w[i] for w in remaining) for i in range(d)]
        n = len(remaining)
        j = max(range(d), key=lambda i: min(sizes[i], n-sizes[i]))
        bit = int(2*sizes[j] >= n)
        minority = [w for w in remaining if w[j] != bit]
        assert j not in selectors and d*len(minority) >= n-1
        groups.append(minority)
        selectors.append(j)
        base.append(bit)
        remaining = [w for w in remaining if w[j] == bit]
    patterns = []
    for group in groups + [remaining]:
        counts = Counter(tuple(w[j] ^ b for j, b in zip(selectors, base, strict=True))
                         for w in group)
        pat, size = counts.most_common(1)[0]
        assert size*d*2**t >= len(words)
        patterns.append(pat)
    assert patterns[-1] == (0,)*t
    # Add the quadratic terms from right to left. All scores are integers.
    penalty = {p: 0 for p in cube(t)}
    for j in reversed(range(t)):
        u = patterns[j]
        assert u[:j+1] == (0,)*j + (1,)
        offset = penalty[u]
        cost = 1 + offset
        for p in penalty:
            penalty[p] += p[j]*(cost*sum(a != b for a, b in
                                          zip(p[j+1:], u[j+1:], strict=True))-offset)
        assert min(penalty.values()) == 0
    assert {p for p, value in penalty.items() if value == 0} == set(patterns)


def sparse_test():
    families = [[w for w in cube(8) if sum(w) == 2],
                [w for w in cube(7) if sum(w) % 2 == 0],
                [w for w in cube(9) if all(sum(w[i:i+3]) == 1 for i in (0, 3, 6))],
                [w+w[:3]+(0, 1) for w in cube(5)]]
    for words in families:
        small = compress(words)
        split_test(words)
        split_test(small)
        print("Sparse or redundant family, before and after projection:",
              (len(words[0]), len(words)), (len(small[0]), len(small)))


def branch_test():
    # On all prices (u,v,z), compute the four-word support via
    # a=max(u+1,v+1)-1, b=max(v+3,u+3)-3, c=a+(a-b),
    # d=max(c,0), e=max(d,d), out=max(e,u+v+z).
    # At (0,0,-1) the first four maxima tie, the fifth is strict.
    zero, u, v = (0, 0), (1, 0), (0, 1)
    points = {zero, u, v}
    decoded, first = {}, {}
    for branch in cube(4):
        rows = []

        def gate(l, r):
            if branch[len(rows)]:
                l, r = r, l
            rows.append(sub(l, r))
            return l

        a = gate(u, v)
        b = gate(v, u)
        c = sub(a, sub(b, a))
        d = gate(c, zero)
        out = gate(d, d)
        for x in product(range(-2, 3), repeat=2):
            if any(dot(x, row) < 0 for row in rows):
                continue
            peak = max(dot(x, p) for p in points)
            assert dot(out, x) == peak
            target = frozenset(p for p in points if dot(p, x) == peak)
            tight = [(j, row) for j, row in enumerate(rows) if dot(x, row) == 0]
            basis = independent_columns(tight)
            selected = [(j, rows[j]) for j in basis]
            recovered = {p for p in points
                         if len(independent_columns(selected + [(4, sub(out, p))])) == len(basis)}
            assert recovered == target
            key = (branch, tuple(basis))
            assert decoded.setdefault(key, target) == target
            if branch == (0, 0, 0, 0):
                first[x] = (target, out)
    assert first[1, 1][1] not in points
    assert first[1, 1][0] != first[0, 0][0]
    assert len(set(decoded.values())) == 7
    assert {f for (_, idx), f in decoded.items() if len(idx) < len(f)} == set(decoded.values())
    print("Face sets decoded from branch and basis:", len(set(decoded.values())))


if __name__ == "__main__":
    box_test()
    product_test()
    sparse_test()
    branch_test()
