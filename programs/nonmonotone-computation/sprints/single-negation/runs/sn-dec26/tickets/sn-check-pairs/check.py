"""Adverse examples for sn-check-pairs. Run with Python 3.12+, assertions on."""

from itertools import product
from math import comb


def primes(columns):
    return {c for c in columns if c - set().union(*(s for s in columns if s < c))}


def profile(gates, output, low):
    """High cofactor in topological order. Gate references are strings.
    A raw leaf i supplies bit i. True and false leaves have special names.
    Retain all proof indices even when supports collide. Outside supports
    may be deduplicated because they induce exactly the same column.
    """
    proofs = {"one": [0], "zero": []}
    for v, (op, l, r) in gates.items():
        for u in (l, r):
            if isinstance(u, int):
                proofs[u] = [1 << u]
        a, b = proofs[l], proofs[r]
        proofs[v] = a + b if op == "|" else [x | y for x, y in product(a, b)]
    outside = {v: set() for v in proofs}
    outside[output].add(0)
    for v in reversed(gates):
        op, l, r = gates[v]
        for u, sibling in ((l, r), (r, l)):
            extra = proofs[sibling] if op == "&" else [0]
            outside[u].update(x | y for x, y in product(outside[v], extra))

    cols = {}
    misses = {}
    for v, inside in proofs.items():
        cols[v] = primes({frozenset(i for i, x in enumerate(inside) if low(x | y))
                          for y in outside[v]})
        if v not in gates or gates[v][0] != "&":
            continue
        _, l, r = gates[v]
        size = len(proofs[r])
        rectangles = [{i * size + j for i, j in product(a, b)}
                      for a, b in product(cols[l], cols[r])]
        for c in cols[v]:
            uncovered = c - set().union(*(s for s in rectangles if s <= c))
            if uncovered:
                misses.setdefault(v, []).append(len(uncovered))
    return proofs, cols, misses


def shared(ties):
    # Physical L is read twice. The guard also feeds the high cofactor.
    # ties=None means the source. Otherwise bit i ties bank i in the wrapper.
    g = {}
    u = list(range(4))
    if ties is not None:
        g.update(p0=("|", 12, 14), p1=("|", 13, 15), P=("&", "p0", "p1"),
                 Q=("&", 12, 13), m0=("&", 4, 5), m1=("&", 6, 7),
                 M=("&", "m0", "m1"), PM=("&", "P", "M"), S=("|", "PM", "Q"))
        for i in range(4):
            g[f"r{i}"] = ("&", "Q", i + (4 if ties >> i & 1 else 8))
            g[f"u{i}"] = ("|", i, f"r{i}")
            u[i] = f"u{i}"
    g.update(left=("|", *u[:2]), right=("|", *u[2:]), L=("|", "left", "right"),
             V=("&", "L", "L"), g0=("&", *u[:2]), g1=("&", *u[2:]),
             G=("|", "g0", "g1"), T=("|", "one", "G"), H=("&", "V", "T"))
    if ties is not None:
        g["out"] = ("&", "S", "H")

    def low(w):
        x = w & 15
        if ties is not None and (w >> 12) & 3 == 3:
            x |= ((w >> 4) & ties) | ((w >> 8) & (15 ^ ties))
        return x & 3 != 3 and x & 12 != 12

    proofs, cols, misses = profile(g, "H" if ties is None else "out", low)
    width = max(map(len, cols.values()))
    if not ties:
        assert width == len(cols["L"]) == 4
        copies = 1 if ties is None else 2
        assert len(proofs["L"]) == 4 * copies
        assert all(len(c) == 3 * copies for c in cols["L"])
        assert misses == {"V": [12 * copies**2]}
        assert not cols["G"]
    else:
        assert width == 8 and set(misses) == {"V"}
        assert sorted(misses["V"]) == ([5, 20] if ties == 2 else [12, 48])
    # A PM proof takes p and q, every a, and direct x0 twice inside V.
    support = (3 << 12) | (15 << 4) | 1
    if ties is not None:
        assert support in proofs["out"] and low(support) == (ties & 2 == 0)
    print("ties", ties, "width", width, "uncovered per missed column", misses)


def redesign():
    # After tying all pairs the answer admits a rewrite with guard Q.
    # It also admits a positive rewrite, tested independently here.
    count = 0
    for x, a, ports in product(range(16), repeat=3):
        p = (ports | (ports >> 2)) & 3 == 3
        q = ports & 3 == 3
        pm = p and a == 15
        u = x | (a if q else 0)
        guard = u & 3 == 3 or u & 12 == 12
        old = (pm or q) and bool(u) and (not guard or guard)
        below = q and bool(x | a)
        new = below or (not q and pm and bool(x))
        assert old == new == ((pm or q) and bool(u))
        assert below <= old
        if p and not q and a == 15:
            assert not below and new == bool(x)
        if q and x == 0:
            assert new == bool(a)
        count += 1
    print("tied inputs checked", count)
    # With a dummy guard the empty matrix needs zero rectangles. The live
    # output and live interior gates each use at most one.
    g = {"dead": ("&", "zero", 0), "out": ("|", "one", "dead")}
    _, cols, misses = profile(g, "out", lambda _: True)
    assert not cols["dead"] and not cols[0] and not cols["zero"]
    assert len(cols["out"]) == max(map(len, cols.values())) == 1 and not misses


def markers(n=8):
    # The left proof carries S, the right context carries T^c.
    # In the matching example these are the selected one-ports. On the
    # vertical grid cut the two boundary words are S and T. In both
    # examples occupancy and x0 hold, so check the guards themselves.
    assert n % 2 == 0
    full = (1 << n) - 1
    half = [s for s in range(full + 1) if 2 * s.bit_count() == n]
    count = 0
    for s, t in product(half, repeat=2):
        left, right = s, full ^ t
        conflict = bool(left & right)
        assert conflict == (s != t)  # also the grid conflict
        bank = left | right == full
        assert not (conflict and bank)
        assert bank == (s == t)
        count += conflict
    assert len(half) == comb(n, n // 2)
    print("matching and grid diagonal", len(half), "accepted conflicts", count)


def grid():
    # Four vertices in cyclic order on a 2 by 2 grid. Each local raw
    # label gives both incident edge values. Split vertices with overlap.
    edges = (3, 6, 12, 9)  # endpoints as masks

    def seen(vertices):
        return sum(1 << i for i, e in enumerate(edges) if e & vertices)

    cuts = []
    for a, b in product(range(16), repeat=2):
        if a.bit_count() == 2 and a | b == 15:
            crossing = seen(a) & seen(15 ^ a)
            assert crossing.bit_count() >= 2
            cuts.append((a, b, seen(a), seen(b), crossing))
    good = overlap = different = one_way = occupied = 0
    for (a, b, i, o, boundary), (c, d, j, p, _) in product(cuts, repeat=2):
        for x, y in product(range(16), repeat=2):
            # Assume full markers on both splices. Use only absence of
            # conflict, even allowing splices with incomplete occupancy.
            delta = x ^ y
            if delta & i & p:
                continue
            # For the directed version only the reference inside and
            # the other outside need to cover every vertex.
            if a | d == 15:
                occupied += 1
                assert not delta & boundary
            if delta & j & o:
                one_way += bool(delta & boundary)
                continue
            assert not delta & boundary
            good += 1
            overlap += bool(a & b or c & d)
            different += a != c
    assert overlap and different and one_way and occupied
    print("two-way compatible", good, "overlap", overlap, "different cuts", different,
          "one-way counterexamples without occupancy", one_way,
          "one-way compatible with occupancy", occupied)


if __name__ == "__main__":
    for mask in (None, 0, 2, 15):
        shared(mask)
    redesign()
    markers()
    grid()
