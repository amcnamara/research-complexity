"""Synthetic table restrictions, reciprocal edges, signed patches and seams."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

base = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(base / x) for x in ("bit-shallow-labels", "bit-bad-seeds")]
from layout import bits, description, tiles
from check_layout import row, value
import check_cube as clock


def number(word):
    return int("".join(map(str, word)), 2)


def reverse(x, m):
    return number(bits(x, m))


def parse(m, data):
    h = (m-1).bit_length()
    t = 2*h + 4
    assert len(data) == 2*m*t
    return [((number(reversed(data[p:p+h])), number(reversed(data[p+h:p+2*h]))),
             tuple(data[p+2*h:p+t])) for p in range(0, len(data), t)]


def swap_convention(data, m):
    # The clock printer gives the first pin weight two in the table index.
    out = list(data)
    t = 2*(m-1).bit_length()+4
    for p in range(t, len(data)+1, t):
        out[p-3], out[p-2] = data[p-2], data[p-3]
    return out


def census(m, data):
    tables = parse(m, data)
    assert description(m, 2, tables) == data
    s, p = clock.decode(m, swap_convention(data, m))
    tails = {reverse(x, m) for x in clock.all_tails(m, s, p)}
    edges = {(x, value(tables[:m], m, x)) for x in tails}
    assert all(value(tables[m:], m, y) == x for x, y in edges)
    assert 0 in tails and (0, 0) not in edges and value(tables[m:], m, 0) == 0
    return edges


class Passive:
    """A missing key is a self proposal, irrelevant to a nonloop cut."""
    def __init__(self, pairs):
        self.a = dict(pairs)

    def __getitem__(self, i):
        return self.a.get(i, i)


def patches(m, edges):
    f, g = Passive(edges), Passive([(b, a) for a, b in edges])
    ends = {}
    observed = {}
    for u in (set(f.a) | set(g.a) | {0}):
        if u and (u in f.a) != (u in g.a):
            ends[u] = 1 if u in g.a else -1
        word = tiles.ports(f, g, u, u)
        grid = tiles.tile(word)
        hits = []
        for x, y in product(range(16), repeat=2):
            colors = (grid[x, y], grid[x+1, y], grid[x+1, y+1], grid[x, y+1])
            for sign in filter(None, tiles.square(*colors, False)):
                X = 24*(1 << m)+16*u+x
                assert X >= 0 and (X >= 32*(1 << m)) == bool(u >> (m-1))
                assert (X - 24*(1 << m)) // 16 == u
                hits.append(sign)
        if hits:
            [observed[u]] = hits
    assert observed == ends
    return ends


def verify_clock():
    graphs = positions = total = flips = sampled = 0
    for m, k, t in ((12, 1, 1), (15, 1, 2), (19, 1, 3), (16, 2, 1)):
        for cut in (False, True):
            base_data = None
            for args in product(range(1 << k), repeat=2*t):
                pairs = list(zip(args[::2], args[1::2]))
                raw, pins, H = clock.encode(m, k, pairs, cut)
                data = swap_convention(raw, m)
                if base_data is None:
                    base_data, fixed = data, pins
                    assert len(set(pins)) == len(pins) == 2*t*k
                assert pins == fixed and [data[i] for i in pins] == [
                    b for a in args for b in bits(a, k)]
                assert all(i in pins or data[i] == b for i, b in enumerate(base_data))
                edges = census(m, data)
                ref, _ = clock.decode(m, clock.encode(m, k, pairs, False)[0])
                path = [0]
                for _ in range(H+3):
                    path.append(reverse(clock.apply(ref, reverse(path[-1], m)), m))
                expected = set(zip(path, path[1:]))
                if cut:
                    expected.remove((path[H+1], path[H+2]))
                assert edges == expected and len(set(path)) == H+4
                ends = patches(m, edges)
                assert ends == ({path[-3]: 1, path[-2]: -1, path[-1]: 1}
                                if cut else {path[-1]: 1})
                odd = sum(data[j] for j in pins) % 2
                assert {u >> (m-1) for u in ends} == {odd}
                assert sum(s * (u >> (m-1)) for u, s in ends.items()) == odd
                positions += len(ends)
                total += 1 << m
                graphs += 1
    for m in (64, 79, 128, 257):
        k, t = clock.sizes(m)
        mask = (1 << k)-1
        for cut in (False, True):
            pairs = [(3*i & mask, (i*i+5) & mask) for i in range(t)]
            data, pins, H = clock.encode(m, k, pairs, cut)
            assert len(set(pins)) == len(pins) == 2*t*k
            for j, p in enumerate(pins):
                aa = [list(ab) for ab in pairs]
                aa[j//(2*k)][(j//k) % 2] ^= 1 << (j % k)
                new, indexes, _ = clock.encode(m, k, aa, cut)
                assert indexes == pins and [i for i, (x, y) in enumerate(zip(data, new))
                                             if x != y] == [p]
                flips += 1
            observed = parse(m, swap_convention(data, m))
            f, _ = clock.decode(m, clock.encode(m, k, pairs, False)[0])
            path = [0]
            for _ in range(H+3):
                path.append(reverse(clock.apply(f, reverse(path[-1], m)), m))
            tails = {x for x in path[:-1]}
            if cut:
                tails.remove(path[-3])
            for x in path:
                for v in [x]+[x ^ (1 << j) for j in range(m)]:
                    y = value(observed[:m], m, v)
                    assert (value(observed[m:], m, y) == v) == (v in tails)
                    sampled += 1
    print("clocks", graphs, "graphs", total, "vertices", positions, "answers",
          flips, "single-bit reprints", sampled, "sampled tails")


def verify_projection():
    m, k = 8, 2
    bank = 1 << k
    X = [0]*(m-3)
    for j in range(bank):
        X[bank+j-3] = j.bit_count() & 1
    zero = row((), lambda: 0)
    pred = [zero, row((2,), int), zero]+[row((2,), lambda t: t & x) for x in X]
    mid = number([0, 1, 0]+X)
    count = repeated = 0
    sizes = Counter()
    for b in (0, 1):
        control = [row((1,), lambda h: b & h), row((1,), lambda h: 1-h), row((1,), int)]
        base_data = None
        w = (m-1).bit_length()
        pins = [i*(2*w+4)+w+j for i in range(3, m) for j in range(k)]
        for a in product(range(bank), repeat=m-3):
            payload = [row((1, bank+j), lambda h, z: z if h else x) for j, x in zip(a, X)]
            data = description(m, 2, control+payload+pred)
            if base_data is None:
                base_data = data
            assert [data[i] for i in pins] == [z for j in a for z in bits(j, k)]
            assert all(i in pins or data[i] == u for i, u in enumerate(base_data))
            target = number([b, 0, 1]+[j.bit_count() & 1 for j in a])
            edges = census(m, data)
            assert edges == {(0, mid), (mid, target)}
            assert patches(m, edges) == {target: 1}
            assert (target & ((1 << (m-3))-1)).bit_count() % 2 == sum(data[i] for i in pins) % 2
            sizes[target] += 1
            repeated += len(set(a)) == 1
            count += 1
    assert len(sizes) == 2**(m-2) and set(sizes.values()) == {2**((k-1)*(m-3))}
    print("projection", count, "graphs", count*(1 << m), "vertices",
          repeated, "all names identical")


def edge(a, b):
    return int((a, b) == (1, 2)) - int((a, b) == (2, 1))


def seam(grid, n):
    up = sum(edge(grid.get((0, y), 0), grid.get((0, y+1), 0)) for y in range(n))
    votes = Counter()
    for y in range(n):
        for x in range(n-y):
            a, b, c = (grid.get(p, 0) for p in ((x, y), (x+1, y), (x, y+1)))
            votes[tiles.sign(a, b, c)] += 1
            if x+1 < n-y:
                votes[tiles.sign(b, grid.get((x+1, y+1), 0), c)] += 1
    assert votes.total() == n*n
    assert votes[1] - votes[-1] == -up
    return -up, min(votes[1], votes[-1])


def verify_seams():
    nets = both = 0
    lo = hi = 0
    for n in range(1, 6):
        free = [(x, y) for y in range(1, n) for x in range(n-y)]
        for colours in product(range(3), repeat=len(free)):
            grid = {(x, 0): 2 for x in range(n+1)}
            grid.update(zip(free, colours))
            charge, neutral = seam(grid, n)
            lo, hi = min(lo, charge), max(hi, charge)
            both += neutral > 0
            nets += 1
    print("right triangles", nets, "both signs", both, "charge range", lo, hi)


def verify_mixed():
    # At z=0 the colour of the specified source is zero. The detached
    # component at z=1 is an edge, a pair of two-cycles or four loops.
    mixed, graphs, zero = 0, 0, row((), lambda: 0)
    one = row((), lambda: 1)
    tag = row((2,), int)
    for mode in ("edge", "cycles", "loops"):
        for red, out, inc in product(range(2), repeat=3):
            if mode == "edge":
                f = [row((2,), lambda z: inc if z else red), one, tag]
                g = [row((2,), lambda z: out & z), zero, tag]
            else:
                if inc or out:
                    continue
                f = [row((2, 0), lambda z, c: c ^ int(mode == "cycles") if z else red),
                     row((2, 1), lambda z, h: int(not z) | h), tag]
                g = [row((2, 0), lambda z, c: z & (c ^ int(mode == "cycles"))),
                     row((2, 1), lambda z, h: z & h), tag]
            values = [[value(t, 3, i) for i in range(8)] for t in [f, g]]
            ends = patches(3, census(3, description(3, 2, f+g)))
            assert ends.get(2+4*red) == 1
            assert len(ends) == (3 if mode == "edge" else 1)
            mixed += len({u >> 2 for u in ends}) > 1
            full = tiles.check_mesh(*values)
            half = {(x-256, y): b for (x, y), b in full.items() if x >= 256}
            margin, _ = seam(half, 256)
            assert margin == sum(s for u, s in ends.items() if u >= 4)
            assert margin == (red+inc-out if mode == "edge" else red)
            graphs += 1
    print("whole meshes", graphs, "mixed", mixed, "unit faces", graphs*512**2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify_clock()
    verify_projection()
    verify_seams()
    verify_mixed()
