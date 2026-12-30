"""Exact finite controls for the boundary move. Run with assertions enabled."""

from collections import Counter, defaultdict
from itertools import combinations, permutations

ID = tuple(range(5))
S = tuple(permutations(ID))
A = [g for g in S if sum(i > j for i, j in combinations(g, 2)) % 2 == 0]


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    return tuple(g.index(i) for i in ID)


def power(g, n):
    r = ID
    for _ in range(n):
        r = mul(r, g)
    return r


def conjugate(g, x):
    return mul(mul(g, x), inv(g))


order = {g: next(n for n in range(1, 61) if power(g, n) == ID) for g in S}


def caps():
    table = defaultdict(list)
    for a in A:
        for b in A:
            h = power(a, 3)
            if h != power(b, 5):
                continue
            m = mul(inv(a), power(b, 2))
            longitude = mul(h, power(inv(m), 15))
            table[m, longitude].append((a, b))
    involutions = [g for g in A if order[g] == 2]
    cycles = [g for g in A if order[g] == 3]
    assert len(involutions) == 15 and len(cycles) == 20
    for m in involutions:
        active = table[m, m]
        assert table[m, ID] == [(m, m)] and len(active) == 8
        centralizer = [g for g in S if mul(m, g) == mul(g, m)]
        a0, b0 = active[0]
        assert len(centralizer) == 8
        assert set(active) == {
            (conjugate(g, a0), conjugate(g, b0)) for g in centralizer
        }
        assert all(order[b] == 5 and order[a] == 3 for a, b in active)
        rows = Counter()
        types = Counter()
        detours = Counter()
        for delta in cycles:
            r = mul(m, delta)
            rel = table[r, ID]
            costs = {
                sum(a != b for a, b in zip(ID, mul(m, conjugate(g, turn))))
                for turn in (delta, inv(delta)) for g in centralizer
            }
            assert costs == {{2: 4, 3: 3, 5: 5}[order[r]]}
            detours[min(costs)] += len(rel)
            rows[order[r], len(rel)] += 1
            # Count precisely the nonabelian type with order-five r.
            for a, b in rel:
                extra = order[r] == 5 and a != ID
                if extra:
                    assert order[a] == 3
                if order[r] == 3:
                    assert order[a] == 3
                if order[r] == 2 or (order[r] == 5 and not extra):
                    assert mul(a, b) == mul(b, a)
                types[extra] += 1
        assert rows == {(2, 1): 4, (3, 7): 8, (5, 11): 8}
        assert types == {False: 68, True: 80}
        assert detours == {3: 56, 4: 4, 5: 88}
        assert 2 * 4 - min(detours) > 0
    print("A5 pairs", len(A)**2, "frames", len(involutions), "rows", sorted(rows.items()))
    print("class factors", types[False], types[True], "detours", sorted(detours.items()))


def cosets():
    u = next(x for x in A if order[x] == 3)
    H = {ID, u, inv(u)}
    coset = {g: frozenset(mul(g, x) for x in H) for g in S}
    family = set(coset.values())
    assert len(family) == 40
    for x in A:
        if order[x] != 3:
            continue
        for y in (x, power(x, 2)):
            fixed = Counter()
            for C in family:
                g = min(C)
                if coset[mul(y, g)] == C:
                    t = conjugate(inv(g), y)
                    assert t in H and t != ID
                    fixed[1 if t == u else -1] += 1
            assert fixed == {1: 2, -1: 2}
    # Direct transfer of the normalized cup-Bockstein cochain on the
    # cyclic bar cycle sum [g | g^j | g]. Read right-to-left on left cosets.
    # Changing the representatives changes the cochain, not its evaluation.
    def transfer(g, size, section):
        assert power(g, size) == ID
        total = 0
        for C in family:
            start = section(C)
            sequence = []
            for j in range(size + 1):
                moved = mul(power(g, j), start)
                representative = section(coset[moved])
                sequence.append((ID, u, inv(u)).index(mul(inv(representative), moved)))
            assert sequence[0] == sequence[-1] == 0
            for j in range(size):
                # The three increments for g, g^j and g (in travel order).
                i1 = sequence[1]
                i2 = (sequence[(j + 1) % size] - sequence[1]) % 3
                i3 = (sequence[(j + 2) % size] - sequence[(j + 1) % size]) % 3
                total += i1 * ((i2 + i3) // 3)
        return total % 3

    for size in (3, 15, 60, 180):
        for gen in (u, inv(u)):
            for section in (min, max):
                assert transfer(gen, size, section) == (size // 3) % 3
    five = next(x for x in A if order[x] == 5)
    assert transfer(five, 15, max) == 0
    for size in (3, 15, 60, 180):
        lifts = [a for a in (1, 4, 7) if size*a % 9 == 0]
        assert bool(lifts) == (size == 180)
    assert all(power(g, 60) == ID for g in S)
    assert power(u, 59) != ID
    for delta in (1, 2):
        a = {0: 68, 1: 80}
        b = {(x + delta) % 3: n for x, n in a.items()}
        overlap = a.keys() & b.keys()
        assert len(overlap) == 1
        assert sum(min(a[i], b[i]) for i in overlap) == 68
    print("cosets", len(family), "fixed signs", sorted(fixed.items()), "both shifts checked")
    print("bar evaluations", [transfer(u, m, min) for m in (3, 15, 60, 180)])


def flags():
    # First subdivision of the 4-simplex boundary. Mark the same three
    # original edges of a triangle. Nodes of the contact graph are edges
    # of the second subdivision, indexed by nested first simplices.
    tetra = []
    for facet in combinations(range(5), 4):
        for order4 in permutations(facet):
            tetra.append(tuple(frozenset(order4[:i]) for i in range(1, 5)))
    marked = frozenset((0, 1, 2))
    contacts = defaultdict(list)
    removed = set()
    count = 0
    for sigma in tetra:
        for perm in permutations(sigma):
            v, e, f, s = (frozenset(perm[:i]) for i in range(1, 5))
            # The other color matching touches no edge on the old graph.
            assert len(f) > 2 and len(s) > 2
            contacts[v, e].append((f, s))
            if {len(x) for x in e} == {1, 2} and all(x <= marked for x in e):
                removed.add((v, e))
            count += 1
    adj = defaultdict(set)
    for x, ys in contacts.items():
        for y in ys:
            adj[y]
            if x not in removed:
                adj[x].add(y)
                adj[y].add(x)
    seen, stack = set(), [next(iter(adj))]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(adj[v] - seen)
    assert seen == set(adj)
    pairs = {e for _, e in removed}
    for e in pairs:
        p, q = [(v, edge) for v, edge in removed if edge == e]
        assert set(contacts[p]) == set(contacts[q])
        y = min(contacts[p], key=lambda k: sorted(map(sorted, k[0])))
        # Consecutive flags across the triangle that omits the 0-color.
        f, s = y
        assert e < f < s and p[0] != q[0]
    assert len(pairs) == 6 and len(removed) == 12
    print("second flags", count, "remaining nodes", len(seen), "leaf pairs", len(pairs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    caps()
    cosets()
    flags()
