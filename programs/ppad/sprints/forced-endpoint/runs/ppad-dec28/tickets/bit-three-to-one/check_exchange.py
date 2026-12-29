"""Finite checks of the two completions and deleted-row involution in exchange.md."""
from itertools import permutations, product


def pointers(size, edges):
    forward = list(range(size))
    backward = list(range(size))
    tails, heads = set(), set()
    for i, j in edges:
        assert i not in tails and j not in heads
        tails.add(i)
        heads.add(j)
        forward[i], backward[j] = j, i
    return tuple(zip(forward, backward))


def ends(table):
    starts, stops = set(), set()
    for i, (y, x) in enumerate(table):
        out = table[y][1] == i
        inc = table[x][0] == i
        if out and not inc:
            starts.add(i)
        if inc and not out:
            stops.add(i)
    assert table[0][1] == 0 and table[0][0] != 0 and table[table[0][0]][1] == 0
    return starts, stops


def changes(before, after):
    return {i for i, (a, b) in enumerate(zip(before, after, strict=True)) if a != b}


def rows(perm):
    return [(i, v) for i, v in enumerate(perm) if v != 0]


def flip(perm, r):
    t = perm.index(0)
    g = list(perm)
    g[r], g[t] = g[t], g[r]
    return tuple(g), t


def check(n):
    # A relabelling uses 0 for s, 1..2n for red, and the rest for blue.
    size = 4 * n
    red = (n + 1, n + 2)
    blue = (2 * n + 1, 2 * n + 2, 2 * n + 3)
    controls = pairs = degenerate = good = 0
    for p in permutations(range(n + 1)):
        t = p.index(0)
        if not t:
            continue
        controls += 1
        edges = rows(p)
        base = pointers(size, edges)
        assert ends(base) == ({0}, {t})
        add = pointers(size, edges + [red])
        assert ends(add) == ({0, red[0]}, {t, red[1]})
        assert changes(add, base) == set(red)
        reroute = pointers(size, edges + [(t, blue[0]), blue[1:]])
        assert ends(reroute) == ({0, blue[1]}, {blue[0], blue[2]})
        assert changes(reroute, base) == {t, *blue}
        for r in range(1, n + 1):
            if r == t:
                continue
            pairs += 1
            q, _ = flip(p, r)
            assert flip(q, t) == (p, r)
            assert q[0] == p[0] and q.index(0) == r
            u = p[r]
            assert q[t] == u
            left = [e for e in edges if e[0] != r]
            right = [e for e in rows(q) if e[0] != t]
            assert left == right
            if u in (r, t):
                degenerate += 1
                continue
            joint = pointers(size, left)
            assert ends(joint) == ({0, u}, {t, r})
            assert changes(base, joint) == {r, u}
            assert changes(pointers(size, rows(q)), joint) == {t, u}
            good += 1
    assert good + degenerate == pairs == (n - 1) * controls
    print(f"n={n} controls={controls} directed exchanges={pairs} "
          f"proper={good} degenerate={degenerate}")


def collisions():
    # Keep the sink label fixed in a guessed transcript. Enumerate all sets
    # of additional observed vertices for one sample with five active red names.
    p = (1, 2, 3, 4, 5, 0)
    t = p.index(0)
    for bits in product((0, 1), repeat=t):
        read = {t} | {i for i in range(t) if bits[i]}
        hit = sum(r in read or p[r] in read for r in range(1, t))
        assert hit <= 2 * len(read) - 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for k in range(2, 7):
        check(k)
    collisions()
