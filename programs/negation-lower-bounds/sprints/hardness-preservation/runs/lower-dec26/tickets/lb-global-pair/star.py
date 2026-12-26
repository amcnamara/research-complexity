"""Incidence, wire and marked-prefix identities, without a circuit search."""
from itertools import combinations, permutations, product
from math import comb


def panels(n):
    pairs = list(combinations(range(n), 2))
    m = len(pairs)
    bits = (0, 1)
    pin = ("pin",)
    vertices = [pin]
    vertices += [("map", e, p, b) for e in pairs
                 for p in permutations(range(n), 2) for b in bits]
    vertices += [(kind, e, b) for kind in ("target", "source")
                 for e in pairs for b in bits]
    W = len(vertices)
    parts = 3*m + 1
    assert W == m*(2*n*(n-1) + 4) + 1
    assert W >= 2*parts
    for parity, slack in product(bits, (0, 1, m, m**2)):
        added = W-2*parts+parity
        v = W + added + 2*slack
        assert (v+1)//2 == parts + added + slack

    def wire(a, b):
        if b == pin or (a[0] != "map" and b[0] == "map" and a != pin):
            return wire(b, a)
        if a == pin:
            if b[0] == "source":
                return b
            if b[0] == "target" and b[2]:
                return b
            return True
        if a[:2] == b[:2]:
            return False
        if a[0] != "map":
            return True
        if b[0] == "map":
            left, right = dict(zip(a[1], a[2])), dict(zip(b[1], b[2]))
            return all(left[x] == right[x] for x in left.keys() & right.keys())
        if b[0] == "target":
            return a[1] != b[1] or a[3] == b[2]
        return tuple(sorted(a[2])) != b[1] or a[3] == b[2]

    wires = {(u, v): wire(u, v) for u, v in combinations(vertices, 2)}
    for u, v in wires:
        assert wires[u, v] == wire(v, u)
    live = [w for w in wires.values() if isinstance(w, tuple)]
    assert len(live) == len(set(live)) == 3*m
    assert all(pin in uv for uv, w in wires.items() if isinstance(w, tuple))
    assert sum(w[0] == "target" for w in live) == m

    def move(z, p, q):
        if isinstance(z, bool) or z == pin:
            return z
        perm = q if z[0] == "source" else p
        i, j = [perm[x] for x in z[1]]
        e = tuple(sorted((i, j)))
        if z[0] != "map":
            return (z[0], e, z[2])
        im = tuple(q[x] for x in z[2])
        return ("map", e, im if i < j else im[::-1], z[3])

    checked = 0
    identity = tuple(range(n))
    for pi in permutations(range(n)):
        for p, q in ((pi, identity), (identity, pi)):
            mu = {v: move(v, p, q) for v in vertices}
            assert set(mu.values()) == set(vertices)
            for (u, v), w in wires.items():
                assert wire(mu[u], mu[v]) == move(w, p, q)
                checked += 1

    # Local truth table for a chosen map p and its two corresponding bits.
    local = 0
    for a in vertices:
        if a[0] != "map":
            continue
        e, f = a[1], tuple(sorted(a[2]))
        for source, target, r, s in product(bits, repeat=4):
            x, y = ("source", f, r), ("target", e, s)
            raw = {("source", f, i): source == i for i in bits}
            raw["target", e, 1] = target
            raw[True] = True
            ok = wire(a, x) and wire(a, y) and raw[wire(pin, x)] and raw[wire(pin, y)]
            assert bool(ok) == (source == r == s == a[3] and s <= target)
            local += 1
    return checked, local


def prefixes(n):
    # Check the identity on prescribed abstract stabilizers and transports.
    # Use a cyclic labelling, all block stabilizers and the full group.
    perms = list(permutations(range(n)))
    rotations = [tuple((x+j) % n for x in range(n)) for j in range(n)]
    families = [rotations] + [[a for a in perms if all((x < b) == (a[x] < b)
                                                        for x in range(n))]
                              for b in range(n)]
    checks = 0
    for group, g in product(families, perms):
        for i in range(n):
            fixed = [a for a in group if a[:i] == tuple(range(i))]
            possible = {g[a[i]] for a in fixed}
            images = (tuple(g[x] for x in a) for a in group)
            assert possible == {f[i] for f in images if f[:i] == g[:i]}
            assert possible and not possible.intersection(g[:i])
            # The hub edge is the sole distinguishing coordinate.
            leaf_count = tuple(n+j+1 if j < i else n for j in range(n))
            assert all((tuple(leaf_count[x] for x in a) == leaf_count) ==
                       (a in fixed) for a in group)
            checks += 1
    return checks


if __name__ == "__main__":
    print("wire comparisons, flag rows:", [panels(n) for n in (3, 4)])
    print("prefix identities:", sum(prefixes(n) for n in range(2, 6)))
