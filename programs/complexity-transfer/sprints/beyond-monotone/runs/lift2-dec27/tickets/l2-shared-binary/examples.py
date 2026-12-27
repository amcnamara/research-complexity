"""Exact small counterchecks for the idle support and Fourier arguments."""
from itertools import combinations, product
from collections import Counter


def star_test(mode):
    """Two one-edge blocks, each with charge one at vertex 0.

    For each common input create independent length-two routes from a charged
    root to duplicate output leaves. Each route has its own interior vertex.
    Alice enables all routes for the current common input if she is common.
    Otherwise the common table assignment does so with slopes. The separate
    player enables one leaf per common input. All offsets are zero.
    """
    words = list(product(range(2), repeat=2))
    common = list(product(words, repeat=2)) if mode == "OR" else words
    private = [0, 1] if mode == "OR" else words

    def leaf(j, x, y):
        if mode == "OR":
            return (j, y[j][x], x & y[1-j][0])
        return (j, x[y[j]], (x[0] ^ x[1]) & y[1-j])

    # A hub distributes the unique constant charge. Both edges of a path
    # have identical private bits. Tests read all paths, including idle ones.
    leaves = list(product(range(2), repeat=3))
    routes = list(product(common, leaves))
    full = {}
    for j, x in product(range(2), private):
        selected = [int(leaf(j, x, y) == out) for y, out in routes]
        for y in common:
            joint = [int(c == y) for c, _ in routes]
            active = [a & b for a, b in zip(joint, selected)]
            assert sum(active) == 1
            answer = routes[active.index(1)][1]
            assert answer[:2] == (j, y[j][x] if mode == "OR" else x[y[j]])
            full[j, x, y] = (selected, joint, answer)

    counts = Counter()
    counts["all full comparisons"] = len(full)
    x0 = private[0]
    y0 = common[0]
    for i, j, y, x in product(range(2), range(2), common, private):
        if y[1-i] != y0[1-i] or (mode == "AND" and x[0] != 0):
            continue
        a, b, end = full[j, x, y]
        a0, b0, end0 = full[j, x0, y0]
        corners = [end, end0, full[j, x, y0][2], full[j, x0, y][2]]
        edges = [(v ^ v0) & (w ^ w0) for v, v0, w, w0 in zip(a, a0, b, b0)]
        assert sum(edges) % 2 == 0  # charged root has zero mixed change
        nonzero = set()
        for out in leaves:
            observed = corners.count(out) % 2
            computed = sum(e for e, (_, z) in zip(edges, routes) if z == out) % 2
            assert observed == computed
            if observed:
                nonzero.add(out)
        if i != j and nonzero:
            assert nonzero == {(j, 0, 0), (j, 0, 1)}
            counts["nonzero idle comparisons"] += 1
        counts["mixed comparisons"] += 1
    assert counts["nonzero idle comparisons"]
    print(mode, dict(counts))


def rank_test():
    # K4 with one edge removed, as when a contact path consumes a connection.
    edges = list(combinations(range(4), 2))[:-1]
    m = len(edges)

    def parity(k):
        return k.bit_count() % 2

    def char(k):
        return 1 - 2 * parity(k)

    def cut(S):
        return sum(parity(S & (1 << u | 1 << v)) << e for e, (u, v) in enumerate(edges))

    shores = {s: cut(s) for s in range(16) if s.bit_count() <= 2}
    b = min(c for c in (v.bit_count() for k, v in shores.items() if k.bit_count() == 2))
    addresses = [sum(1 << (2*e + ((x >> e) & 1)) for e in range(m)) for x in range(1 << m)]
    columns = range(1 << (2*m))
    full = (1 << m) - 1
    counts = Counter()
    for charge in range(16):
        if not parity(charge):
            continue
        matrix = []
        for z in range(1 << m):
            summands = {s: char(charge & s) * char(z & (full ^ c)) for s, c in shores.items()}
            total = sum(summands.values())
            matrix.append(total)
            for v in range(4):
                if parity(charge & (1 << v)) == parity(z & cut(1 << v)):
                    continue
                keep = [s for s in shores if s.bit_count() == 2 and not s & (1 << v)]
                assert all(shores[s].bit_count() >= b for s in keep)
                assert total == sum(summands[s] for s in keep)
                counts["defective vertex tests"] += 1
        for x, addr in enumerate(addresses):
            row = [matrix[sum(((y >> (2*e + ((x >> e) & 1))) & 1) << e for e in range(m))]
                   for y in columns]
            # Unnormalized Fourier transform on the *whole* Bob side.
            for i in range(2*m):
                bit = 1 << i
                for u in columns:
                    if u & bit == 0:
                        row[u], row[u ^ bit] = row[u] + row[u ^ bit], row[u] - row[u ^ bit]
            for other in addresses:
                assert row[other] == len(columns) * (other == addr)
                counts["top coefficients"] += 1
    print("Index", dict(counts), "half-cut", b)


if __name__ == "__main__":
    for name in ("OR", "AND"):
        star_test(name)
    rank_test()
