"""Finite checks of dual splicing and of the printed rotating disk cap.

Run with python3 check.py. No hyperbolic geometry or knot recognition here.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def subdivide(tetrahedra):
    """Color is implicit in position in each flag."""
    vertices = {}
    result = []
    for tetra in tetrahedra:
        for p in permutations(tetra):
            result.append(tuple(vertices.setdefault(frozenset(p[:i]), len(vertices))
                                for i in range(1, 5)))
    return result


def product_source():
    """Three ordered copies of the tetrahedral sphere times an interval."""
    for slab in range(3):
        for face in combinations(range(4), 3):
            for i in range(3):
                yield (tuple(4 * slab + x for x in face[:i+1]) +
                       tuple(4 * ((slab+1) % 3) + x for x in face[i:]))


def winding_control(edges):
    """For the S1 x S2 example, measure signed crossings of the 2/0 seam."""
    def winding(tour):
        block = 12 * 24**2
        return sum({(2, 0): 1, (0, 2): -1}.get((i // block, j // block), 0)
                   for i, j in tour)

    assert winding(edges) == 0
    neighbors = defaultdict(set)
    for i, j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    # Ordinary undirected Hierholzer tour. Always take the smallest neighbor.
    stack = [0]
    walk = []
    while stack:
        i = stack[-1]
        if neighbors[i]:
            j = min(neighbors[i])
            neighbors[i].remove(j)
            neighbors[j].remove(i)
            stack.append(j)
        else:
            walk.append(stack.pop())
    walk.reverse()
    assert walk[0] == walk[-1] and len(walk) == len(edges) + 1
    ordinary = list(zip(walk, walk[1:]))
    assert {tuple(sorted(e)) for e in ordinary} == {tuple(sorted(e)) for e in edges}
    w = winding(ordinary)
    print(f"S1 x S2 winding: disk-oriented=0 ordinary={w}")
    assert w == -14


def tour_test(name, source, check_winding=False):
    tetra = subdivide(subdivide(source))
    n = len(tetra)
    assert n == 24**2 * len(source)
    flags = defaultdict(list)
    contacts = []
    for i, t in enumerate(tetra):
        contacts.append((t[:2], t[2:]))
        for f in combinations(t, 3):
            chosen = [e for e in contacts[-1] if set(e) <= set(f)]
            assert len(chosen) == 1
            flags[f].append((i, chosen[0]))
    assert len(flags) == 2 * n

    # Independently recover the links of the selected edges. Each face
    # provides a dual edge in one link, with two incident chain flags.
    links = defaultdict(lambda: defaultdict(list))
    face_of = {}
    for f, ((i, e), (j, other)) in flags.items():
        assert e == other and i != j
        links[e][i].append(j)
        links[e][j].append(i)
        face_of[tuple(sorted((i, j)))] = f
    assert len(face_of) == 2 * n
    assert sum(len(adj) for link in links.values() for adj in link.values()) == 4 * n

    successor = {}
    incoming = defaultdict(dict)
    boundary = Counter()
    expected = Counter()
    for edge, link in links.items():
        start = min(link)
        prev, cur = min(link[start]), start
        visited = set()
        while cur not in visited:
            visited.add(cur)
            left, right = link[cur]
            assert prev in (left, right) and left != right
            nxt = left if right == prev else right
            incoming[cur][edge] = (prev, cur)
            successor[prev, cur] = (cur, nxt)
            # The dual edge cur -> f -> nxt comes from a negative flag
            # [edge,f,tetra[cur]] and a positive flag [edge,f,tetra[nxt]].
            f = face_of[tuple(sorted((cur, nxt)))]
            for i, sign in ((cur, -1), (nxt, 1)):
                boundary[f, tetra[i]] += sign
                boundary[edge, tetra[i]] -= sign
                boundary[edge, f] += sign
                expected[f, tetra[i]] = sign
            prev, cur = cur, nxt
        assert cur == start and prev == min(link[start]) and visited == link.keys()

    def cycles(succ):
        pending = set(succ)
        assert pending == set(succ.values())
        sizes = []
        while pending:
            x = first = next(iter(pending))
            length = 0
            while x in pending:
                pending.remove(x)
                y = succ[x]
                assert x[1] == y[0]
                x = y
                length += 1
            assert x == first
            sizes.append(length)
        return sizes

    assert len(cycles(successor)) == len(links)
    assert {key: c for key, c in boundary.items() if c} == dict(expected)
    assert len(expected) == 4 * n
    assert {tuple(sorted(e)) for e in successor} == face_of.keys()
    for order in (range(n), reversed(range(n))):
        parent = {e: e for e in links}

        def root(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        switches = 0
        succ = successor.copy()
        for i in order:
            x, y = contacts[i]
            a, b = root(x), root(y)
            if a != b:
                parent[a] = b
                u, v = incoming[i][x], incoming[i][y]
                succ[u], succ[v] = succ[v], succ[u]
                switches += 1
        assert switches == len(links) - 1
        assert succ.keys() == successor.keys() and cycles(succ) == [2 * n]
    print(f"{name}: tetra={n} flags={4*n} disks={len(links)} "
          f"switches={switches} one tour of length {2*n} in both orders")
    if check_winding:
        winding_control(succ.keys())


def disk(q, m):
    """Boundary 0,...,qm-1. Center qm."""
    n = q * m
    for sector in range(q):
        lo, hi = sector * m, (sector + 1) * m
        yield n, lo, hi % n
        move_left = True
        while hi - lo > 1:
            new = lo + 1 if move_left else hi - 1
            yield lo, hi % n, new
            if move_left:
                lo = new
            else:
                hi = new
            move_left = not move_left


def cap_test(q, m):
    n = q * m

    def vertex(i, t):
        if t == 3:
            return n if i == n else (i - m) % n
        return (n + 1) * t + i

    def prism(simplex, t):
        order = sorted(simplex)
        for pivot in range(len(order)):
            bot = [vertex(i, t) for i in order[:pivot + 1]]
            top = [vertex(i, t + 1) for i in order[pivot:]]
            yield tuple(sorted(bot + top))

    triangles = {tuple(sorted(tri)) for tri in disk(q, m)}
    assert len(triangles) == n
    assert {tuple(sorted(vertex(i, 3) for i in tri)) for tri in triangles} == triangles
    tets = {tet for tri in triangles for t in range(3) for tet in prism(tri, t)}
    assert all(len(set(t)) == 4 for t in tets) and len(tets) == 9 * n

    faces = Counter(face for tet in tets for face in combinations(tet, 3))
    assert set(faces.values()) == {1, 2}
    outside = {face for face, count in faces.items() if count == 1}
    expected = {face for i in range(n) for t in range(3)
                for face in prism((i, (i + 1) % n), t)}
    assert outside == expected and len(outside) == 6 * n
    assert set(Counter(e for f in outside for e in combinations(f, 2)).values()) == {2}

    # In each link count vertices via edges, edges via faces, triangles via tets.
    stars = Counter(v for tet in tets for v in tet)
    edges = {edge for face in faces for edge in combinations(face, 2)}
    f0 = Counter(v for edge in edges for v in edge)
    f1 = Counter(v for face in faces for v in face)
    assert len(stars) == 3 * (n + 1)
    for v, count in stars.items():
        center = v % (n + 1) == n
        assert f0[v] - f1[v] + count == (2 if center else 1)
        assert count <= (6 * q if center else 6 * 6)

    print(f"q={q} m={m} tetra={len(tets)} side={len(outside)} "
          f"maxStar={max(stars.values())} "
          f"maxSideStar={max(stars[v] for v in stars if v % (n+1) != n)}")


def lattice_test(q, charges):
    m = len(charges)
    n = q * m
    k = sum(charges)
    period = 3 * n
    prefix = [0]
    for charge in charges:
        prefix.append(prefix[-1] - charge)

    def height(s, slab):
        # Lift of v in units 1/(3qm), measured in the provisional framing.
        turns, r = divmod(s, m)
        return 3 * s - slab * m + period * (prefix[r] - turns * k)

    for s in range(n):
        assert height(s + n, 0) - height(s, 0) == period * (1 - q * k)
        assert height(s + m, 3) - height(s, 0) == -period * k
        assert height(s + 1, 0) - height(s, 0) == 3 - period * charges[s % m]
        # Forward instead of backward rotation would fail on the seam.
        assert (height(s - m, 3) - height(s, 0)) % period != 0
    for u in range(m + 1):
        ends = sorted(height(u + j * m, t) % period for j in range(q) for t in range(3))
        assert all(b - a == m for a, b in zip(ends, ends[1:] + [ends[0] + period]))
    assert q * k + (1 - q * k) == 1
    if k:
        assert abs(1 + q * k) > 1  # Omitting the correction changes H_1.


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    tour_test("boundary of 4-simplex", list(combinations(range(5), 4)))
    tour_test("boundary of 4-cross-polytope", list(product(*[(2*i, 2*i+1) for i in range(4)])))
    tour_test("S1 x S2", list(product_source()), check_winding=True)
    for q in (9, 60):
        for m in (1, 2, 3, 7, 31, 128):
            cap_test(q, m)
            for charges in ([0] * m, [3] * m, [-4] * m, [(-1)**i for i in range(m)]):
                lattice_test(q, charges)
    print("48 lattice tests passed, including seam and shear negative controls")
