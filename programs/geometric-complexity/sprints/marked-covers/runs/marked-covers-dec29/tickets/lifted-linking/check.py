"""Trace the two visits to each zero-handle on actual lifted dual tours.

Run with python3 check.py. Only standard-library integer operations are used.
This tests combinatorial sheet transport and the signed contact count. The
geometric input at a ball is its specified mixed linking, not a knot diagram.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def product_tets():
    # Staircase triangulation of boundary(tetrahedron) times a 3-edge circle.
    for slab in range(3):
        for face in combinations(range(4), 3):
            for i in range(3):
                yield slab, (tuple(4 * slab + x for x in face[:i+1])
                             + tuple(4 * ((slab+1) % 3) + x for x in face[i:]))


def source(copies):
    base = list(product_tets())
    assert len(base) == 36 and copies in (1, 2)
    # For two copies remove the same open tetrahedron in slab 1 and
    # identify its boundary by a transposition. This misses both cut spheres.
    sep = 12
    slab, (a, b, c, d) = base[sep]
    assert slab == 1
    glue = {a: b, b: a, c: c, d: d}
    assert min(glue) >= 4  # no vertex on either 2/0 cut sphere
    for copy in range(copies):
        for k, (slab, t) in enumerate(base):
            if copies == 2 and k == sep:
                continue
            vertices = tuple(glue.get(v, v+12) for v in t) if copy else t
            yield (copy, slab), vertices


def subdivide(tagged):
    vertices = {}
    for tag, tet in tagged:
        for perm in permutations(tet):
            yield tag, tuple(vertices.setdefault(frozenset(perm[:j]), len(vertices))
                             for j in range(1, 5))


def then(p, q):
    return tuple(q[k] for k in p)


def inverse(p):
    return tuple(p.index(k) for k in range(len(p)))


def monodromy_size(generators, identity):
    group = {identity}
    pending = [identity]
    while pending:
        p = pending.pop()
        for q in generators:
            r = then(p, q)
            if r not in group:
                group.add(r)
                pending.append(r)
    return len(group)


def circuits(copies, generators, identity):
    tags, contacts = [], []
    flags = defaultdict(list)
    for t, (tag, tet) in enumerate(subdivide(subdivide(source(copies)))):
        tags.append(tag)
        contacts.append((tet[:2], tet[2:]))
        for j in range(4):
            face = tet[:j] + tet[j+1:]
            flags[face].append((t, contacts[t][int(j < 2)]))
    assert len(contacts) == (36 if copies == 1 else 70) * 24**2
    assert len(flags) == 2 * len(contacts)

    def across(i, j):
        a, x = tags[i]
        b, y = tags[j]
        if a != b:
            # A puncture face may border a neighboring slab. Crossing
            # between summands is disjoint from both cut spheres.
            return identity
        if (x, y) == (2, 0):
            return generators[a]
        if (x, y) == (0, 2):
            return inverse(generators[a])
        return identity

    links = defaultdict(lambda: defaultdict(list))
    for (i, e), (j, f) in flags.values():
        assert e == f and i != j
        links[e][i].append(j)
        links[e][j].append(i)
    turns, incoming, transport = {}, {}, {}
    for disk, link in links.items():
        t = start = min(link)
        prev = first = min(link[t])
        seen, p = set(), identity
        while t not in seen:
            seen.add(t)
            a, b = link[t]
            assert a != b and prev in (a, b)
            nxt = b if a == prev else a
            incoming[t, disk] = prev, t
            turns[prev, t] = t, nxt
            transport[prev, t] = across(prev, t)
            p = then(p, transport[prev, t])
            prev, t = t, nxt
        assert (prev, t) == (first, start) and seen == link.keys()
        assert p == identity
    assert len(turns) == 2 * len(contacts)
    return contacts, links.keys(), turns, incoming, transport


def tree_switches(contacts, disks, order):
    parent = {d: d for d in disks}

    def root(d):
        while d != parent[d]:
            parent[d] = parent[parent[d]]
            d = parent[d]
        return d

    tree = set()
    for t in order:
        a, b = map(root, contacts[t])
        if a != b:
            tree.add(t)
            parent[a] = b
    assert len(tree) == len(disks) - 1
    return tree


def trace(contacts, turns, incoming, transport, tree, identity):
    succ = turns.copy()
    for t in tree:
        a, b = (incoming[t, e] for e in contacts[t])
        succ[a], succ[b] = succ[b], succ[a]

    # Label all visits using only the switched successor and dual transition.
    # A visit records the map from starting sheet to sheet at this ball.
    visits = {}
    edge = start = min(succ)
    p = identity
    while edge not in visits:
        visits[edge] = p
        edge = succ[edge]
        p = then(p, transport[edge])
    assert edge == start and p == identity and visits.keys() == turns.keys()

    # Return from every excursion through the tree to the original sheet.
    # This comparison uses the *unswitched* disk successor.
    for edge, nxt in turns.items():
        assert visits[nxt] == then(visits[edge], transport[nxt])

    pairs = {}
    for t, disks in enumerate(contacts):
        a, b = (visits[incoming[t, e]] for e in disks)
        if t in tree:
            assert a == b
        else:
            pairs[t] = (a, b)
    return pairs

def twist_check():
    # One polygonal turn by p(t), -p(t), both strands oriented up in t.
    # Viewed from +y, detect projected crossings and compute the signs of
    # det(tangent of overpass, tangent of underpass, viewing direction).
    turn = [(2, 1), (-1, 2), (-2, -1), (1, -2), (2, 1)]
    for points, sign in ((turn, 1), (turn[::-1], -1)):
        hits = []
        for (x, y), (u, v) in zip(points, points[1:]):
            if x*u < 0:
                h = y*abs(u) + v*abs(x)  # sign of y on the first strand
                assert h
                hits.append(1 if (x-u)*h > 0 else -1)
        assert hits == [sign, sign]
        assert sum(hits) == 2 * sign


def count(pairs, sigmas, weights, sheets):
    direct = [[0 for _ in sheets] for _ in sheets]
    formula = [[0 for _ in sheets] for _ in sheets]
    for t, (first, second) in pairs.items():
        # In each physical lifted ball, identify the two starting sheets
        # that supply its strings. Count only hits with another component.
        w = weights[t]
        for ball in sheets:
            i, j = first.index(ball), second.index(ball)
            if i != j:
                direct[i][j] += w
                direct[j][i] += w
        for i, j in enumerate(sigmas[t]):
            formula[i][j] += w
            formula[j][i] += w
            formula[i][i] -= 2*w
    for i in sheets:
        direct[i][i] = -sum(direct[i])
    assert all(sum(row) == 0 for row in formula)
    assert formula == direct
    return direct


def determinant(a):
    if not a:
        return 1
    return sum((-1)**j * v * determinant([row[:j] + row[j+1:] for row in a[1:]])
               for j, v in enumerate(a[0]))


def run(generators):
    d = len(generators[0])
    sheets = tuple(range(d))
    contacts, disks, turns, incoming, transport = circuits(len(generators), generators, sheets)
    print(f"d={d} balls={len(contacts)} disks={len(disks)} tour={len(turns)}")
    for reverse in (False, True):
        order = range(len(contacts))
        tree = tree_switches(contacts, disks, reversed(order) if reverse else order)
        pairs = trace(contacts, turns, incoming, transport, tree, sheets)
        sigmas = {t: then(a, inverse(b)) for t, (a, b) in pairs.items()}
        freq = Counter(sigmas.values())
        size = monodromy_size(freq, sheets)
        assert size == (2 if d == 2 else 6)
        if any(g != inverse(g) for g in generators):
            assert any(p != inverse(p) for p in freq)
        deck = [u for u in permutations(sheets)
                if all(then(u, v) == then(v, u) for v in freq)]
        assert len(deck) == (2 if d == 2 else 1)
        moved = len(pairs) - freq[sheets]
        assert moved > 0

        def matrix(weight):
            return count(pairs, sigmas, {t: weight(t) for t in pairs}, sheets)

        assert matrix(lambda _: 0) == [[0]*d for _ in sheets]
        # Change just one non-tree ball by a full twist in each direction.
        one = next(t for t, p in sigmas.items() if p != sheets)
        minus = matrix(lambda t: -int(t == one))
        assert minus != [[0]*d for _ in sheets]
        assert matrix(lambda t: int(t == one)) == [[-v for v in row] for row in minus]
        matrix(lambda t: t % 5 - 2)  # exercise mixed signs and multiplicities

        a = matrix(lambda _: -1)
        for x in product((-1, 0, 1), repeat=d):
            form = sum(x[i] * a[i][j] * x[j] for i in sheets for j in sheets)
            assert form == sum(n * sum((x[i] - x[p[i]])**2 for i in sheets)
                               for p, n in freq.items())
            assert (form == 0) == (len(set(x)) == 1)
        for q in (9, 30, 101):
            det = determinant([[int(i == j) + q*a[i][j] for j in sheets] for i in sheets])
            assert det >= 1 + d*q**(d-1) and det % q == 1
            if d == 2:
                assert minus == [[2, -2], [-2, 2]]
                assert det == 1 + 4*moved*q
            if q == 30:
                print(f"  reverse={reverse} monodromy={size} deck={len(deck)} "
                      f"moved={moved} A={a} determinant(q=30)={det}")


if __name__ == "__main__":
    twist_check()
    run([(1, 0)])
    run([(1, 0, 2), (0, 2, 1)])
    run([(1, 0, 2), (1, 2, 0)])
