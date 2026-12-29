"""Small finite controls for the copy layers and their cut widths."""
from collections import defaultdict
from itertools import combinations, product

from probes import answers, conjugate, edges, locality, source


def arcs(k):
    """Identity, rotate left, and rotate left with the last bit toggled."""
    n = 1 << k
    rotate = [(i << 1) % n | (i >> (k - 1)) for i in range(n)]
    assert sorted(rotate) == list(range(n))
    return [(i, j) for i in range(n) for j in (i, rotate[i], rotate[i] ^ 1)]


def crossing(k):
    n = 1 << k
    pairs = arcs(k)
    worst = n
    for indices in combinations(range(n), n // 2):
        left = set(indices)
        by_label = [sum(i in left and j not in left for i, j in pairs[t::3])
                    for t in (1, 2)]
        assert 2 * k * sum(by_label) >= n
        best = max(by_label)
        worst = min(worst, best)
        label = 1 + by_label.index(best)
        paths = [[("u", i), ("v", 3 * i + label), ("w", j),
                  ("v", 3 * j), ("u", j)]
                 for i, j in pairs[label::3] if i in left and j not in left]
        assert len({v for path in paths for v in path}) == 5 * best
    return worst


def cut_width(table, cut):
    """The table lists true words. Include an empty residual if present."""
    suffixes = defaultdict(set)
    for word in table:
        prefix = word & cut
        suffixes[prefix].add(word ^ prefix)
    nonempty = len({frozenset(values) for values in suffixes.values()})
    return nonempty + (len(suffixes) < (1 << cut.bit_count()))


def order_width(table, sequence):
    mask = 0
    width = 1
    for i in sequence:
        mask |= 1 << i
        width = max(width, cut_width(table, mask))
    return width


def best_width(table, m):
    # Minimise the worst cut by choosing the last bit of each prefix set.
    best = [1]
    for mask in range(1, 1 << m):
        prev = min(best[mask ^ (1 << i)] for i in range(m) if mask >> i & 1)
        best.append(max(prev, cut_width(table, mask)))
    return best[-1]


def check(k, b, tagged, full):
    assert tagged or b == 0
    # Little-endian coordinates c,[t],d then n groups u_i,w_i,v_i*,v_i0,v_i1.
    n = 1 << k
    first = 2 + int(tagged)
    m = first + 5 * n
    pairs = arcs(k)
    u = [first + 5 * i for i in range(n)]
    w = [i + 1 for i in u]
    v = [i + delta for i in u for delta in (2, 3, 4)]
    d = 1 << (first - 1)

    def place(bits, values):
        return sum(x << i for i, x in zip(bits, values, strict=True))

    def transfer(x, a, out, indices):
        return place(out, ((x >> a[i]) & 1 for i in indices))

    def hinge(x):
        return x ^ transfer(x, w, v, (j for _, j in pairs))

    def proposal(x, succ, changed):
        if tagged and not (x & 2):
            return b | d if succ else 0
        y = b | (2 if tagged else 0)
        if succ:
            y |= d | transfer(x, u, w, range(n))
            if changed:
                y |= transfer(x, u, v, (j for _, j in pairs))
        else:
            y |= transfer(x, w, u, range(n))
            y |= transfer(x, w, v, (i for i, _ in pairs))
        return y

    def layer(changed):
        ans = {b | d} if tagged else set()
        control = b | (2 if tagged else 0)
        for data in range(1 << n):
            x = control | place(u, ((data >> i) & 1 for i in range(n)))
            x |= transfer(x, u, v, (i for i, _ in pairs))
            y = control | d | place(w, ((data >> i) & 1 for i in range(n)))
            if changed:
                y = hinge(y)
            assert proposal(x, True, changed) == y
            assert proposal(y, False, changed) == x
            ans.update((x, y))
        return ans - {0}

    small, large = layer(False), layer(True)
    assert {hinge(x) for x in small} == large
    for tab in (small, large):
        assert len(tab) == (2 << n) + (1 if tagged else -1)
        assert all(x & 1 == b for x in tab)
    grouped = order_width(small, range(m))
    separated = order_width(small, list(range(first)) + u + w + v)
    assert grouped <= 5 and separated >= (1 << n) - int(not tagged)
    if full:
        cube = range(1 << m)
        h = [hinge(x) for x in cube]
        assert locality(h) == 2 and all(h[y] == x for x, y in enumerate(h))
        for changed, table in enumerate((small, large)):
            s, p = [[proposal(x, d0, changed) for x in cube] for d0 in (True, False)]
            assert max(locality(s), locality(p)) == 1 + tagged
            assert source(s, p) and answers(s, p) == table
            assert len(edges(s, p)) == (1 << n) + tagged
            if changed == 0:
                rewritten = conjugate(h, h, s), conjugate(h, h, p)
            else:
                assert rewritten == (s, p)
        opt = [best_width(t, m) for t in (small, large)]
    else:
        opt = "skipped"
    print(f"n={n} b={b} K={1+tagged} grouped={grouped} separated={separated} minima={opt}")


def varying_support():
    # Supplied names in the first two rows are the two payload positions.
    cube = range(8)
    h = [x ^ (3 if x & 4 else 0) for x in cube]
    supports = set()
    for a in range(4):
        for b in range(4):
            s = [4 * ((a >> ((x >> 1) & 1)) & 1) +
                 2 * ((b >> (x & 1)) & 1) + 1 for x in cube]
            assert edges(s, [0] * 8) == {(0, s[0])}
            f = conjugate(h, h, s)
            assert locality(f) <= 2
            supports.add(tuple(i for i in (4, 2, 1)
                               if any((f[x] ^ f[x ^ i]) & 2 for x in cube)))
    assert supports == {(), (4, 2), (4, 1), (2, 1)}


def shared_centres():
    # The two centres of each edge share the same data register in both phases.
    # Use a triangle with coordinates (c,t,d,a0,a1,a2,z01,z12,z20), MSB first.
    cube = range(512)
    def head(a):
        return ((a << 1) & 7) | (a >> 2)

    s, p, h = [], [], []
    for x in cube:
        a = (x >> 3) & 7
        s.append(128 | (x & 120) | head(a))
        p.append((x & 120) | a)
        h.append(x ^ (head(a) if x & 128 else 0))
    assert locality(h) == 3 and all(h[y] == x for x, y in enumerate(h))
    assert source(s, p) and len(edges(s, p)) == 16
    ss, pp = conjugate(h, h, s), conjugate(h, h, p)
    assert ss == [128 | (x & 120) for x in cube] and pp == p
    assert max(locality(ss), locality(pp)) == 1
    assert answers(ss, pp) == {h[x] for x in answers(s, p)}


def selectors(colour):
    # One edge with first centre the root. c,t,i,j,a,b,d,z,f,g are MSB first.
    def pack(*bits):
        return sum(bit << position for position, bit in enumerate(reversed(bits)))

    h, s, p = [], [], []
    cube = range(1024)
    for x in cube:
        c, t, i, j, a, b, d, z, f, g = ((x >> pos) & 1 for pos in reversed(range(10)))
        left, right = (1 - d) & a, d & b
        s.append(pack(colour, 1, i, j, a, b, d, z, left, right))
        p.append(pack(colour & i, 0, i, i, i & a, j & b, i & d, f | g, 0, 0))
        h.append(pack(c, t, i, j, a, b, d, z ^ (left | right),
                      f ^ (t & left), g ^ (t & right)))
    assert h[0] == 0 and all(h[y] == x for x, y in enumerate(h))
    assert locality(h) == 4 and max(locality(s), locality(p)) == 2
    ss, pp = conjugate(h, h, s), conjugate(h, h, p)
    assert source(ss, pp) and locality(ss) == 1 and locality(pp) == 8
    expected = {(0, pack(colour, 1, 0, 0, 0, 0, 0, 0, 0, 0))}
    for a, b, d in product((0, 1), repeat=3):
        expected.add(tuple(pack(colour, t, 1, 1, a, b, d, 0, 0, 0) for t in (0, 1)))
    assert edges(ss, pp) == expected == {(h[x], h[y]) for x, y in edges(s, p)}
    assert answers(ss, pp) == {x for e in expected for x in e} - {0}


def red_example():
    # Three vertex bits c,a,d. S=(1,c,1), P=(a,0,0).
    s = [5 | ((x & 4) >> 1) for x in range(8)]
    p = [(x & 2) << 1 for x in range(8)]
    assert source(s, p) and max(locality(s), locality(p)) == 1
    assert answers(s, p) == {4, 5, 7}


if __name__ == "__main__":
    varying_support()
    shared_centres()
    selectors(0)
    selectors(1)
    red_example()
    for k in (1, 2, 3):
        for b, tagged in ((0, False), (0, True), (1, True)):
            check(k, b, tagged, full=(k == 1))
    print("Minimum best-label crossing counts for k=1..4:",
          [crossing(k) for k in range(1, 5)])
