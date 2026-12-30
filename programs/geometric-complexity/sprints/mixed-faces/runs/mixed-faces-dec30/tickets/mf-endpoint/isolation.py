"""Finite checks for equality isolation. Python standard library only."""
from itertools import product


def graph(m):
    # Source/sink are the only shared vertices. The direct arc is the
    # all-ones word in both banks.
    out = set()
    for bank in 'XY':
        def leaf(i):
            return (bank, i)

        def split(lo, hi):
            if hi-lo < 2:
                return
            mid = (lo+hi)//2
            hub = (bank, lo, hi)
            for i in range(lo, mid):
                out.add((leaf(i), hub))
            for j in range(mid, hi):
                out.add((hub, leaf(j)))
            split(lo, mid)
            split(mid, hi)
        split(0, m)
        for i in range(m):
            out.add(('s', leaf(i)))
            out.add((leaf(i), 't'))
    out.add(('s', 't'))
    assert len(out) <= 1+4*m+2*m*(m-1).bit_length()
    return out


def paths(m):
    out = {}
    for a, b in graph(m):
        out.setdefault(a, []).append(b)
    masks = {}

    def visit(u, x, y, arcs):
        if u == 't':
            assert (x, y) not in masks
            masks[x, y] = arcs
            return
        for v in out[u]:
            a, b = x, y
            if v != 't' and len(v) == 2:
                bank, j = v
                if bank == 'X':
                    a |= 1 << j
                else:
                    b |= 1 << j
            visit(v, a, b, arcs | {(u, v)})
    visit('s', 0, 0, set())
    assert len(masks) == 2**(m+1)-1
    assert all(x*y == 0 for x, y in masks)
    added = []
    for q in range(2**m):
        for i in range(m):
            x = q ^ (1 << i)
            for flip in (False, True):
                def lookup(u, v):
                    return masks.get((v, u) if flip else (u, v), set())
                delta = lookup(x, 0)-lookup(q, 0)
                assert 1 <= len(delta) <= 3
                # New arcs vanish for every other opposite word. For a
                # nonempty x these words are outside both special faces.
                if not x:
                    assert all(not (delta & lookup(x, w)) for w in range(1, 2**m))
                added.append(len(delta))
    return len(masks), len(added), max(added)


def corners(m):
    words = list(product(range(2), repeat=m))
    n = special = 0
    for H in product((-1, 1), repeat=m*m):
        for orientation in (0, 1):
            lines = [H[a::m] if orientation else H[m*a:m*(a+1)] for a in range(m)]
            for q in words:
                for x, y in product(words, repeat=2):
                    E = [i for i in range(m) if x[i] != q[i]]
                    value = sum(m+(x[i]-q[i])*sum(h*t for h, t in zip(lines[i], y))
                                for i in E)
                    cover = any(not all(y) or any(h == x[i]-q[i] for h in lines[i])
                                for i in E)
                    assert (value > 0) == cover
                    if all(y):
                        got = sum(m+(1-2*q[i])*sum(lines[i]) for i in E)
                        assert value == got
                        special += 1
                    if all(x):
                        got = sum((1-y[b])+(1+lines[i][b])*y[b]
                                  for i in E for b in range(m))
                        assert value == got
                        special += 1
                    if not all(y):
                        assert value >= len(E)
                    n += 1
    return n, special


if __name__ == "__main__":
    records = [paths(m) for m in range(1, 13)]
    print("paths, changes, maximum new arcs",
          sum(t[0] for t in records), sum(t[1] for t in records),
          max(t[2] for t in records))
    data = [corners(m) for m in range(1, 4)]
    print("sign/word cases, special cube computations", *map(sum, zip(*data)))
