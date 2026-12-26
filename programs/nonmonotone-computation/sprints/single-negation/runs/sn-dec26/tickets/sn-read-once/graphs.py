"""Full-cube cofactor identities, port cut covers, and actual source tables."""
from functools import cache
from itertools import combinations, product

from seed import make, Positive, decide, profile
from compiler import supports


def subsets(xs):
    for i in range(1 << len(xs)):
        yield tuple(x for j, x in enumerate(xs) if i >> j & 1)


def parts(word):
    mask = word
    while True:
        yield mask
        if not mask:
            return
        mask = (mask - 1) & word


def hit(edges, word):
    return any(e & word == e for e in edges)


def boundary(edges, mask):
    return {e & mask for e in edges if 0 < e & mask < e}


def carve(m, edges):
    @cache
    def cut(X):
        value = sum(0 < e & X < e for e in edges)
        if X.bit_count() == 1:
            return value, (X,)
        return min((max(value, cut(Y)[0], cut(X ^ Y)[0]),
                    (X,) + cut(Y)[1] + cut(X ^ Y)[1])
                   for Y in parts(X) if 0 < Y < (X ^ Y))
    return cut((1 << m)-1)


def proof_cover(m, C, rest, tree):
    """Certify the grouping in (9) by checking all occupancy continuations."""
    tests = 0
    for inside in tree:
        edge_mask = sum(boundary(C, inside))
        outside = ((1 << m)-1) ^ inside
        for extra in (0,) + rest:
            patterns = {}
            for i in parts(inside):
                if hit(C, i | extra):
                    continue
                replies = tuple(hit(C, i | o | extra) for o in parts(outside))
                assert patterns.setdefault(i & edge_mask, replies) == replies
                tests += len(replies)
    return tests


def formula(g, a, d, U, V, q, qrest, r, c, z):
    # (8); qrest = 0 gives (4).
    j = V & q
    W = V & (q | r)
    return (U & (d if z else a)) | (W & (z | (r & g) | (j & (r | U | c)))) | (
        V & qrest & (r | U | c))


def exhaustive():
    m = 4
    full = (1 << m)-1
    L = tuple(1 << i | 1 << j for i, j in combinations(range(m), 2))
    words = both = replies = groups = retained = 0
    for C in subsets(L):
        rest = tuple(e for e in L if e not in C)
        width, tree = carve(m, C)
        assert all(len(boundary(C, v)) <= width for v in tree)
        replies += proof_cover(m, C, rest, tree)
        for o, b in product(parts(full), repeat=2):
            p = int(o | b == full)
            q, r0 = int(hit(C, o)), int(hit(rest, o))
            for t, s, r, c, g in product(range(2), repeat=5):
                U, V = t & s & p, t & s
                for a, d in ((0, 0), (0, 1), (1, 1)):
                    expected = (U & (a if g else d)) | (V & r) | (V & (q | r0) & (U | c))
                    old = [formula(g, a, d, U, V, q | r0, 0, r, c, z) for z in range(2)]
                    new = [formula(g, a, d, U, V, q, r0, r, c, z) for z in range(2)]
                    assert old[1 ^ (g | (V & (q | r0)))] == expected
                    assert new[1 ^ (g | (V & q))] == expected
                    assert new[0] == old[0] and new[1] <= old[1]
                    if not r0 or q:
                        assert new[1] == old[1]
                    if t and s and not (r or c or b) and o in L:
                        assert not expected and old[1] and new[1] == int(o in C)
                        retained += 1
                    words += 1
                    both += q & r0
        # All possible inside/outside unions in the roles argument, including
        # overlapping ones. Test every split of the overlap, with omitted
        # vertices assigned to either side.
        for S, T in product(parts(full), repeat=2):
            if any((S & a) and (T & (e ^ a))
                   for e in C for a in (e & -e, e ^ (e & -e))):
                continue
            Z = full ^ (S | T)
            for free in parts((S & T) | Z):
                side = (S & ~T) | free
                assert all((e & side) in (0, e) or (e & Z) for e in C)
                groups += 1
    print("K4 retained graphs", 1 << len(L), "abstract cases", words, "both", both,
          "edge tests", retained, "port replies", replies, "partitions", groups)


def actual():
    # Construct all high proof alternatives of (4) except the entirely
    # rejected branches rG, J(...), and the private high seed branch.
    seed, root, keep, l, r, v = make(2)
    m = 4
    src = Positive(seed.n + 2*m + 5)
    o = [2 + seed.n + i for i in range(m)]
    b = [x + m for x in o]
    u, vv, s, alt, _c = range(b[-1] + 1, b[-1] + 6)
    P = src.fold("&", [src.add("|", x, y) for x, y in zip(o, b)])
    Q = src.fold("|", [src.add("&", x, y) for x, y in combinations(o, 2)])
    U, V = src.add("&", u, src.add("&", s, P)), src.add("&", vv, s)
    W = src.add("&", V, src.add("|", Q, alt))
    wire = list(range(2 + seed.n))
    for op, x, y in seed.gates.values():
        wire.append(src.add(op, wire[x], wire[y]))
    top = src.add("|", src.add("&", U, wire[root]), src.add("&", W, 1))

    def ok(word):
        ports = (word >> seed.n) & 15
        high = ports.bit_count() >= 2 and word >> (vv - 2) & 1 and word >> (s - 2) & 1
        return not high and keep(word & ((1 << seed.n)-1))

    counts = profile(src, top, ok)
    assert counts[wire[l]] == counts[wire[r]] == (6, 4, 0)
    assert counts[wire[v]] == (1, 1, 1)
    assert decide(src, counts, 4)[0] == 1
    terms = supports(src, top)[0][top]
    print("essential exterior under switch, high supports", len(terms), "passing",
          sum(map(ok, terms)), "product", counts[wire[v]])


if __name__ == "__main__":
    actual()
    exhaustive()
