"""Checks for irregular selectors and the permission reduction. Python 3."""
from itertools import combinations, product

from window import Gates, front, plan


def placed(d):
    """Exercise the actual tree and releases at every rank and both marker values."""
    b = 2*((d+2)//8)+1
    k = (b//2).bit_length()
    s = b-(1 << k)
    assert 1 <= s <= b//2
    cases = 0
    for num, dynamic in [(0, False), (s-1, False), (s, False), (b//2, False), (s, True)]:
        boundaries, layout = plan(d, num, dynamic)
        n = b-num
        h = (n-1).bit_length()
        assert len(layout) == n and h == k + (num < s)
        g = Gates(2*(d+1))
        ranks = [g.one & (g.one << (2*j)) for j in range(d+2)]
        marker = sum(2 << (2*j) for j in range(d+1))
        flags, release = front(g, ranks, layout, dynamic, marker)
        assert g.unary == h
        assert g.unary+g.binary == 4*((1 << h)-1)+2*dynamic+2*(2*n-1)
        assert sum(f.bit_count() for f in flags) == 2*(d+1)
        for z in (0, 1):
            picked = []
            for j, (lo, hi) in enumerate(zip(boundaries, boundaries[1:])):
                assert 1 <= hi-lo <= 4
                for r in range(lo, hi):
                    pos = 2*r+z
                    leaf, = [i for i, flag in enumerate(flags) if (flag >> pos) & 1]
                    anchor = layout[leaf][0]
                    assert 0 <= r-anchor < min(8, d-1-anchor)
                    assert not ((release[j % 2] >> pos) & 1)
                    both = not ((release[1-j % 2] >> pos) & 1)
                    if dynamic:
                        assert both == permission(j, z, s)
                    if r == lo:
                        picked.append(both)
                    cases += 1
            assert not picked[-1] and sum(picked) == num
        for r in (d-1, d):
            # The rank bypass is paid for independently of the active leaf.
            assert ranks[d-1] >> (2*r) & 3 == 3
    return cases


def permission(j, z, s):
    if j < 2:
        return j == z
    return j % 2 == 1 and 3 <= j <= 2*s-1


def embed():
    """Actual port masks of K5. Internal-edge additions stay fixed on each chain."""
    groups = [(0, 1), (2, 3), (4,)]
    owner = {v: i for i, block in enumerate(groups) for v in block}
    edges = list(combinations(range(5), 2))
    special = (0, 2)
    inc = [[e for e in edges if v in e] for v in range(5)]
    crossing = [e for e in edges if owner[e[0]] != owner[e[1]]]
    units = [(v, e) for e in crossing if e != special for v in e]
    d = 2*len(crossing)
    bounds, _ = plan(d, 0)
    extra = [(v, tuple(int(f == e) for f in inc[v])) for v, e in ((1, (0, 1)), (3, (2, 3)))]
    words = {}
    for x in range(4):
        for j, r in enumerate(bounds[:-1]):
            ports = set()
            for v in range(5):
                options = [range(2) if (v, e) in units[:r] else [int(v == 0 and e == special)]
                           for e in inc[v]]
                ports.update((v, t) for t in product(*options))
            assert ports.isdisjoint(extra)
            ports.update(p for i, p in enumerate(extra) if x >> i & 1)
            for v, t in ports:
                assert sum(bit for bit, e in zip(t, inc[v]) if e == special) == (v == 0)
            dim = 0
            for block in groups:
                border = [e for e in crossing if set(e).intersection(block)]
                inside = [e for e in edges if set(e).issubset(block)]
                points = set()
                for bits in product((0, 1), repeat=len(border)+len(inside)):
                    val = dict(zip(border+inside, bits))
                    if all((v, tuple(val[e] for e in inc[v])) in ports for v in block):
                        points.add(bits[:len(border)])
                free = [set(a) for a in zip(*points)]
                assert points and points == set(product(*free))
                dim += sum(len(a)-1 for a in free)
            assert dim == r
            words[j, x] = ports
    for (j, x), small in words.items():
        for (i, y), big in words.items():
            assert (small <= big) == (j <= i and x & y == x)
    return words, len(bounds)-1


def check_actions(words, b):
    """Exhaust all marker truth tables and all permitted answers on the embedded grid."""
    k = (b//2).bit_length()
    s = b-2**k
    grid = sorted(words)
    preds = {y: [x for x in grid if words[x] < words[y]] for y in grid}
    monotone = 0
    for marker in range(16):
        f = [(marker >> i) & 1 for i in range(4)]
        mono = all(f[i] <= f[j] for i, j in product(range(4), repeat=2) if i & j == i)
        monotone += mono
        allowed = [(j, x) for j, x in grid if permission(j, f[x], s)]
        assert len(allowed) == 4*s
        success = 0
        for chosen in product((0, 1), repeat=len(allowed)):
            overlap = {key for key, z in zip(allowed, chosen) if z}
            ans = {p: 0 if p in overlap else 1 << (1 - p[0] % 2) for p in grid}
            level = {}
            for y in grid:
                level[y] = max((level[x]+int(bool(ans[x] & ~ans[y]))
                                for x in preds[y]), default=0)
            if max(level.values()) < (1 << k):
                success += 1
                assert overlap == set(allowed)
                for x in range(4):
                    assert level[0, x] == 0 and ans[0, x] >> 1 == f[x]
        assert success == int(mono)
        if mono and f[0] < f[-1]:
            # A switch after the first block glues two tight chains.
            switched = [(0, 0)]+[(j, 3) for j in range(1, b)]
            assert sum(p in allowed for p in switched[:-1]) == s+1
    return monotone


if __name__ == "__main__":
    print("Selector, release and offset checks:", sum(placed(d) for d in range(14, 515, 2)))
    words, b = embed()
    print("K5 grid words:", len(words), "blocks:", b)
    print("Tight markers among 16 truth tables:", check_actions(words, b))
