"""Finite controls on marker fields, overlap and fractional laws.

The band checks use an interior rectangle, not a whole compiled graph.
Patch radius Q is a small scale control. The separation proof for R uses
a dependency bound, not extrapolation from these patches.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

D, J, Q = 48, 72, 4
TOP = D + 8 * J
WIDTH, HEIGHT = 336, TOP + 48
BASES = tuple(60 + 33*i for i in range(7))
SITE = 4
WORDS = tuple(w for w in product(range(2), repeat=3) if sum(w) % 2 == 0)


def floors():
    a = F(1)
    rows, factors = [], []
    for _ in range(HEIGHT + 1):
        rows.append([i * a.numerator // a.denominator for i in range(WIDTH + 1)])
        p, q = (2, 1) if a <= 3 else (1, 3)
        factors.append((p, q))
        a = a * p / q
    return rows, factors


def usable_rows():
    # Independently divide according to the actual slope, including equality.
    a = F(1)
    out = []
    for y in range(HEIGHT):
        if a <= 3:
            a *= 2
        else:
            a /= 3
            if F(9, 8) <= a <= F(4, 3):
                out.append(y)
    assert out[0] == 2
    jumps = Counter(b-a for a, b in zip(out, out[1:]))
    assert set(jumps) <= {5, 8, 13}
    print("Successive usable rows", sorted(jumps.items()))
    return [y for y in out if D <= y <= TOP]


def select(usable, word):
    rows = set(usable)
    for j, gap in enumerate(word, 1):
        u = min(y for y in usable if y >= D + 2*j*J)
        v = min(y for y in usable if y >= u+14)
        assert 14 <= v-u <= 26
        if gap:
            rows.difference_update(range(u+1, v))
    rows = sorted(rows)
    assert sum(b-a >= 14 for a, b in zip(rows, rows[1:])) == sum(word)
    return rows


def modify(orig, factors, selected, on):
    # Increment floors first. Read markers back from digit and carry fields only.
    seq = [r.copy() for r in orig]
    first = 0
    for j, y in enumerate(selected):
        if j:
            first ^= int(y-selected[j-1] >= 14)
        row = orig[y+1]
        for col, x in enumerate(BASES):
            for offset in (0, 9):
                if offset and not ((not col and first) or (col == SITE and on)):
                    continue
                i = next(i for i in range(x+offset, x+offset+8)
                         if row[i+1] - row[i] == 2)
                seq[y+1][i] += 1
    assert first == 0
    changed, marks = [], {}
    for y in range(HEIGHT):
        p, q = factors[y]
        a, b = seq[y], seq[y+1]
        carry = [p*u-q*v for u, v in zip(a, b)]
        modifications = {}
        for i in range(WIDTH):
            d, e = a[i+1]-a[i], b[i+1]-b[i]
            l, r = carry[i:i+2]
            assert 1 <= d <= 6 and -1 <= l <= 2 and -1 <= r <= 2
            assert p*d - q*e == r-l
            if q == 3 and l == -1:
                marks.setdefault(y, set()).add(i)
            if (a[i] != orig[y][i] or a[i+1] != orig[y][i+1] or
                    b[i] != orig[y+1][i] or b[i+1] != orig[y+1][i+1]):
                modifications[i] = d, l, r
        changed.append(modifications)
    assert sorted(marks) == selected
    return changed, marks


def read_links(marks):
    bits = {(i, y): int(any(i < x <= i+16 for x in row))
            for y, row in marks.items() for i in row
            if not any(i-16 <= x < i for x in row)}
    anchors = sorted(bits)
    east, west, up, down = {}, {}, {}, {}
    for i, y in anchors:
        assert 50 < i < WIDTH-50 and 30 < y < HEIGHT-30
        for sign, horizontal, vertical in [(1, east, up), (-1, west, down)]:
            h = [(x, z) for x, z in anchors if z == y and 26 <= sign*(x-i) <= 40]
            assert len(h) <= 1
            horizontal[i, y] = h[0] if h else None
            v = [(x, z) for x, z in anchors if abs(x-i) <= 7 and 1 <= sign*(z-y) <= 26]
            if v:
                dz = min(abs(z-y) for _, z in v)
                v = [(x, z) for x, z in v if abs(z-y) == dz]
            assert len(v) <= 1
            vertical[i, y] = v[0] if v else None
    score = 0
    for a in anchors:
        for f, g in ((east, west), (west, east), (up, down), (down, up)):
            assert f[a] is None or g[f[a]] == a
        e, v = east[a], up[a]
        if e:
            assert bool(v) == bool(up[e])
            if v:
                assert east[v] == up[e] and v[1] == up[e][1]
        if not west[a] and (not down[a] or not v):
            assert bits[a] == 0
        if v:
            assert bool(west[v]) == bool(west[a]) and bool(east[v]) == bool(east[a])
            long = v[1] - a[1] >= 14
            assert (bits[v] ^ bits[a]) == int(long and not west[a])
            if west[a] and long:
                score += bits[a]
    return len(anchors), score

def patches():
    orig, factors = floors()
    usable = usable_rows()
    variants, anchors, scores = {}, 0, []
    for word in WORDS:
        selected = select(usable, word)
        for on in (0, 1):
            changed, marks = modify(orig, factors, selected, on)
            count, score = read_links(marks)
            assert count == len(BASES)*len(selected)
            assert score == on*sum(word)
            scores.append(score)
            anchors += count
            variants[word, on] = changed
    print("Decoded anchors and scores", anchors, scores)

    # Keep the coordinate and the entire patch of modified letters. Each such
    # signature refines the ordinary cell data for this fixed centre.
    x = BASES[SITE]
    regions = Counter()
    for i in range(x-1-Q, x+17+Q):
        for y in range(D-Q, TOP+2+Q):
            def key(w, on):
                data = variants[w, on]
                return tuple((a, b, info) for a in range(y-Q, y+Q+1)
                             for b, info in data[a].items() if abs(b-i) <= Q)
            pairs = {w: (key(w, 0), key(w, 1)) for w in WORDS}
            coords = [j for j in range(3) if all(pairs[v] == pairs[w]
                      for v in WORDS for w in WORDS if v[j] == w[j])]
            assert coords
            regions["constant" if len(coords) == 3 else str(coords[0])] += 1
            response = Counter()
            for off, on in pairs.values():
                response[off] -= 1
                response[on] += 1
            assert all(delta % 2 == 0 for delta in response.values())
    assert len(regions) == 4
    print("Sites of patch tests by word dependence", sorted(regions.items()))


def probability(M, a, b):
    w = F(M, 2)
    def falling(x, j):
        return prod(x-i for i in range(j))
    return falling(w, a)*falling(w, b)/falling(M, a+b)


def laws():
    states = 0
    for r in [2, 3, 4, 6, 10, 17]:
        M, w = 2*r+1, F(2*r+1, 2)
        for n in range(r+1):
            assert sum(comb(n, a)*probability(M, a, n-a) for a in range(n+1)) == 1
            for a in range(n+1):
                b = n-a
                p = probability(M, a, b)
                assert p > 0
                if n < r:
                    nxt = probability(M, a+1, b)
                    assert p == nxt + probability(M, a, b+1)
                    assert a + (M-n)*nxt/p == w
                    states += 1
        first = M*probability(M, 1, 0)
        second = M*(M-1)*probability(M, 2, 0)
        assert second - 2*r*first + r*(r+1) == F(-1, 4)
    print("Positive conditioning profiles", states)

    # Verify conditional sums on the coarser answers too. Each group can
    # appear repeatedly and an exchange observation may hide two bits.
    r = 6
    M = 2*r+1
    coarse = Counter()
    for pat in product((0, 1), repeat=8):
        a = [sum(pat[2*g:2*g+2]) for g in range(4)]
        pw = prod(probability(M, u, 2-u) for u in a)
        answer = (pat[0] ^ pat[2], pat[1] | pat[4], pat[5] & pat[7], pat[0] ^ pat[6])
        coarse[answer, -1] += pw
        for g, u in enumerate(a):
            one = probability(M, u+1, 2-u)/probability(M, u, 2-u)
            coarse[answer, g] += pw*(u + (M-2)*one)
    for ans, g in coarse:
        if g != -1:
            assert 2*coarse[ans, g] == M*coarse[ans, -1]
    print("Nontrivial coarsenings", sum(g == -1 for _, g in coarse))


def exchange():
    # A separate small subcubic graph, not a compiler instance. Its 5-cycle
    # tests a boundary-boundary edge. Varying tail lengths make the type of
    # a moved name nonconstant. All radius-two balls depend on at most one bit.
    from itertools import permutations

    m = 5
    edges = [(i, i+1) for i in range(65)] + [(0, 4)]
    size = 66
    ends, readers = [], []
    for j in range(2*m):
        x = 9 + 6*j
        for _ in range(1 if j % 2 == 0 else 3):
            prev = x
            edges.append((x, size))
            x = size
            size += 1
        ends.append(x)
        if not j % 2:
            readers.append(prev)
    pairs = list(zip(ends[::2], ends[1::2]))
    adj = [set() for _ in range(size)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    assert max(map(len, adj)) == 3

    def image(ball, perm):
        return tuple(sorted((min(perm[a], perm[b]), max(perm[a], perm[b]))
                            for a, b in ball))

    balls, types = [], []
    for v in range(size):
        nodes = {v}
        for _ in range(2):
            nodes = nodes.union(*(adj[x] for x in nodes))
        ball = [(a, b) for a, b in edges if a in nodes and b in nodes]
        balls.append(ball)
        types.append(min(image(ball, {v: 0, **dict(zip(order, range(1, len(nodes))))})
                         for order in permutations(nodes-{v})))
    assert (2, 3) in balls[0]
    assert all(types[a] != types[b] for a, b in pairs)
    full = {}
    for bits in product(range(2), repeat=m):
        perm = list(range(size))
        for use, (a, b) in zip(bits, pairs):
            if use:
                perm[a], perm[b] = b, a
        named = [(image(balls[perm[x]], perm), types[perm[x]]) for x in range(size)]
        assert Counter(t for _, t in named) == Counter(types)
        for j, v in enumerate(readers):
            assert tuple(sorted((v, pairs[j][bits[j]]))) in named[v][0]
        full[bits] = named

    def read(x, ones):
        return full[tuple(int(i in ones) for i in range(m))][x]

    deps = [{i for i in range(m) if read(x, {i}) != read(x, set())}
            for x in range(size)]
    assert not deps[0] and max(map(len, deps)) == 1
    for bits, data in full.items():
        active = {i for i in range(m) if bits[i]}
        assert all(read(x, active & deps[x]) == data[x] for x in range(size))
    histogram = Counter(types)
    observed = 0
    for x in range(size):
        totals, mass = Counter(), Counter()
        for y in range(size):
            union = sorted(deps[x] | deps[y])
            for pattern in product(range(2), repeat=len(union)):
                ones = {i for i, bit in zip(union, pattern) if bit}
                p = probability(m, len(ones), len(union)-len(ones))
                answer = read(x, ones)[0]
                if x == y:
                    mass[answer] += p
                totals[answer, read(y, ones)[1]] += p
        for answer, p in mass.items():
            assert all(totals[answer, t] == p*n for t, n in histogram.items())
            observed += 1
    print("Exchange test, names, assignments, conditioning atoms", size, len(full), observed)


if __name__ == "__main__":
    patches()
    laws()
    exchange()
