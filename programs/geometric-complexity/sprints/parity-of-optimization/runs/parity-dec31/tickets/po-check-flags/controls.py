"""Fixed face, order and margin checks. Standard library, integer arithmetic only."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    assert len(a) == len(b)
    return tuple(x - y for x, y in zip(a, b))


def residue(a):
    return tuple(x % 2 for x in a)


def det(rows):
    if not rows:
        return 1
    return sum((-1)**j * e * det([r[:j] + r[j + 1:] for r in rows[1:]])
               for j, e in enumerate(rows[0]) if e)


def normal(face):
    a, b, c = face
    x, y = sub(b, a), sub(c, a)
    z = tuple(x[i-2] * y[i-1] - x[i-1] * y[i-2] for i in range(3))
    assert dot(z, x) == dot(z, y) == 0
    return tuple(t // gcd(*z) for t in z)


# Both tetrahedra are binary. Only C is the two-bit target.
C = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1))
E = ((0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1))


def trapped(tetra):
    ns = [normal(tri) for tri in combinations(tetra, 3)]
    return {d for d in product(range(2), repeat=3)
            if any(d) and all(dot(d, a) % 2 == 0 for a in ns)}


def index_test():
    assert abs(det(C[1:])) == 1 and abs(det(E[1:])) == 2
    assert not trapped(C) and trapped(E) == set(E[1:])
    assert len([v for v in C if v[0] == 0]) == 2
    switched = [v for v in C if v[2] == v[0]]
    assert len(switched) == 3 and dot(normal(switched), C[1]) % 2 == 1
    print("nonzero residues in every facet tangent, control and target",
          len(trapped(E)), len(trapped(C)))


def three_bits():
    # The eight augmented columns have one primitive signed relation.
    # Dropping one column of each sign gives the facets, all simplices.
    labels = tuple(product(range(2), repeat=3))
    pts = [(a, b, c, a*b, a*c, b*c) for a, b, c in labels]
    signed = [(-1)**sum(w) for w in labels]
    assert all(dot(signed, coord) == 0 for coord in zip(*[(1,) + p for p in pts]))
    assert all(abs(det([(1,) + p for p in seven])) == 1
               for seven in combinations(pts, 7))
    full = frozenset(range(8))
    facets = [full - {i, j} for i, j in combinations(full, 2) if signed[i] != signed[j]]
    assert len(facets) == 16

    def tangent(face):
        # Even-cardinality subsets give all reduced differences, by saturation.
        return {tuple(sum(pts[i][j] for i in subset) % 2 for j in range(6))
                for r in range(0, len(face)+1, 2) for subset in combinations(face, r)}

    faces = {frozenset(s) for f in facets for size in range(1, 7)
             for s in combinations(f, size)} | {full}
    spaces = {f: tangent(f) for f in faces}
    counts = Counter()
    for f in faces:
        d = 6 if f == full else len(f) - 1
        assert len(spaces[f]) == 2**d
        if d == 0:
            continue
        children = facets if f == full else [f - {i} for i in f]
        assert all(spaces[c] < spaces[f] and 2*len(spaces[c]) == len(spaces[f])
                   for c in children)
        assert set.intersection(*(spaces[c] for c in children)) == {(0,)*6}
        counts[d] += 1
    print("three-bit positive faces by dimension", dict(sorted(counts.items())))


def price(scores):
    a, b, c, d = scores
    return b-a, c-a, d-b-c+a


def flag_test():
    # Two chart pairs, their hull and a comparison bypassed by that hull.
    # Only the given 4-label face table is being tested.
    slots = ((0, 1), (2, 3), (0, 1, 2, 3), (0, 3))
    orders = [p for p in permutations(range(4)) if p.index(2) > max(p.index(0), p.index(1))]
    assert len(orders) == 8
    good = Counter()
    survivors = inactive = 0
    for a, b in permutations(range(4), 2):
        for order in orders:
            prev = [set(slot) for slot in slots]
            marks, changes = [], []
            for losses in ({}, {a: -1}, {a: -1024, b: -1}):
                # Last price is taken up to the common factor 1024.
                score = [losses.get(i, 0) for i in range(4)]
                u = price(score)
                assert [dot(u, v) for v in C] == [x-score[0] for x in score]
                curr = [{i for i in slot if all(score[i] >= score[j] for j in slot)}
                        for slot in slots]
                assert all(x <= y for x, y in zip(curr, prev))
                prev = curr
                m = next(i for i in order if len(curr[i]) > 1)
                x, y = curr[m]  # exactly two labels at the first change
                inactive += (m == 3)
                marks.append(order.index(m))
                changes.append(sub(C[x], C[y]))
            assert marks == sorted(marks)
            if len(set(marks)) == 3:
                assert det(changes) % 2
                good[order] += 1
            survivors += (len(set(marks)) == 1)
    assert len(good) == len(orders) and survivors and inactive
    print("tetrahedron, flags per order with 3 marks", sorted(good.values()),
          "constant-mark flags across orders", survivors, "bypassed marks", inactive)


def sum_faces():
    # On each tied simplex the complete list of strict orders exposes
    # all vertices, including those of the two indicated sums.
    mono = Counter()
    for k in (1, 2, 3):
        for face in combinations(range(4), k+1):
            base = {residue(C[i]) for i in face}
            for sign in (1, -1):
                active, doubled, extra = set(), set(), set()
                for order in permutations(face):
                    scores = [-10]*4
                    for j, i in enumerate(order):
                        scores[i] = j
                    u = price(scores)
                    pts = [tuple(2*(1 + sign*x) for x in p) for p in C]
                    x = C[order[-1]]
                    y = pts[order[-1] if sign > 0 else order[0]]
                    assert all(dot(u, x) > dot(u, C[i]) for i in face if x != C[i])
                    assert all(dot(u, y) > dot(u, pts[i]) for i in face if y != pts[i])
                    active.add(tuple(a+b for a, b in zip(x, y)))
                    doubled.add(y)
                    # One fixed wire 2C + [0,p(10)] has variable binary
                    # rank on the different triangles with real rank two.
                    choice = C[int(scores[1] > scores[0])]
                    extra.add(tuple(2*a+b for a, b in zip(x, choice)))
                assert {residue(p) for p in active} == base
                assert len(active) == len(face) * (1 if sign > 0 else k)
                if k == 1:
                    assert gcd(*sub(*active)) == 3 and gcd(*sub(*doubled)) == 2
                if k == 2 and sign == 1:
                    assert len(extra) >= 3
                    p, q, r = list(extra)[:3]
                    assert any(normal((p, q, r)))
                    mono[len({residue(z) for z in extra})] += 1
    assert mono == {1: 2, 2: 2}
    # An odd tied term need not be a vertex.
    assert {x % 2 for x in (0, 1, 2)} != {x % 2 for x in (0, 2)}
    print("triangle wire, residue counts and frequencies", sorted(mono.items()))


def loose_trial():
    # A and B compare disjoint label pairs as in flag_test. The third
    # comparison uses their outputs. The last is an identical-input tie.
    # At the two prices below B chooses label 2. A ties and uses label 1.
    # The three nontrivial formal rows are a basis in both charts.
    rows = [sub(C[0], C[1]), sub(C[2], C[3]), sub(C[1], C[2])]
    assert abs(det(rows)) == 1
    for drop in (0, 1):
        u = price([0, 0, -drop, -999-drop])
        gaps = [dot(row, u) for row in rows] + [0]
        assert gaps == [0, 999, drop, 0]
        radii = [0, 0, 0]
        for t in {2*max(map(abs, u)), *(2*abs(g) for g in gaps)} - {0}:
            q = [6*abs(g) for g in gaps]
            c = min([t] + [max(0, t-x, x-2*t) for x in q])
            rank = sum(x < t for x in q[:3])
            assert all(x < t or x > 2*t for x in q) and c > 0
            for k in (1, 2):
                if rank <= k:
                    radii[k] = max(radii[k], c)
        r = 2-drop
        assert radii[1:] == ([0, 1998] if not drop else [2, 1992])
        assert 3*min(abs(g) for g in gaps if g) > radii[r]
        if drop:
            assert 3*drop < radii[2]  # applying the tight margin here would be false
        print("real rank", r, "two widths", radii[1:])


def dense_patch():
    # An isolated equality on a proper subspace, despite dominance on
    # every bounded probe. These are test pieces, not a block output.
    b = (0, -2, 0)
    p = (0, -999, 1)
    M = 101
    assert max(abs(dot(b, v)) for v in product(range(-6, 7), repeat=3)) < M
    slope = tuple(M*a + t for a, t in zip(p, b))
    u = (0, -M, -999*M-2)
    assert dot(b, u) > 0 and dot(slope, u) == 0
    assert slope[2] != 0  # outside the target edge direction e_1
    readings = [dot(slope, (0, u[1], u[2]+step)) for step in (-1, 0, 1)]
    assert readings == [-M, 0, M]
    print("proper exceptional set, transverse readings", readings)


def orders_test():
    # Abstract physical maxima, indexed 0..6. Two incomparable
    # predecessors in each of the lower blocks. Lower-block activity
    # is unconstrained at a center of greater dimension.
    level = (3, 2, 2, 2, 1, 1, 1)
    mark = {3: 0, 2: 3, 1: 6}
    local = [(1, 3), (2, 3), (4, 6), (5, 6)]
    forced = [(mark[k+1], i) for i, k in enumerate(level) if k < 3]
    masks = [(k, bits) for k in mark for bits in product((0, 1), repeat=7)
             if all(j < k or bit == (i == mark[k])
                    for i, (j, bit) in enumerate(zip(level, bits)))]
    assert len(masks) == 73
    for deps in (local, local + forced):
        orders = [p for p in permutations(range(7))
                  if all(p.index(a) < p.index(b) for a, b in deps)]
        failed = sum(next(g for g in p if bits[g]) != mark[k]
                     for p in orders for k, bits in masks)
        assert orders and (failed > 0) == (deps == local)
        print("ancestry", deps != local, "orders", len(orders), "bad order-mask pairs", failed)


if __name__ == "__main__":
    index_test()
    three_bits()
    flag_test()
    sum_faces()
    loose_trial()
    dense_patch()
    orders_test()
