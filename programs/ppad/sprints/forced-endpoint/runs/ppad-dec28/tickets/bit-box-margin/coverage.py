"""Enumerate small boards for coverage.md. No endpoint search procedure."""

from collections import Counter
from itertools import product


def outer(w):
    return {(w-1, 0): 0, (w, 0): 1}


def audit(s, t, radius, expected, labels):
    w = s*t
    counts, net = Counter(), Counter()
    hit = Counter()
    crossings = 0
    for x, y in product(range(2*w), range(w)):
        a, b, c, d = [labels.get(p, 2) for p in
                      ((x, y), (x+1, y), (x+1, y+1), (x, y+1))]
        box = x//s, y//s
        for u, v, z in ((a, b, c), (a, c, d)):
            if {0, 1}.issubset((u, v, z)):
                crossings += 1
            if len({u, v, z}) == 3:
                sig = 1 if (v-u) % 3 == 1 else -1
                net[box] += sig
                counts[box] += 1
                hit[(x >= w) ^ (sig < 0)] += 1
    for p, z in labels.items():
        x, y = p
        if x in (0, 2*w) or y in (0, w):
            assert z == outer(w).get(p, 2)
    assert sum(net.values()) == 1
    for r in (0, 1):
        charged = [p for p, a in net.items() if a and (p[0] >= t) == r]
        assert len({net[p] > 0 for p in charged}) <= 1
        for x, y in counts:
            if (x >= t) == r:
                assert any(max(abs(x-i), abs(y-j)) <= radius for i, j in charged)
    d = sum(a for (i, j), a in net.items() if i >= t)
    assert (d > 0) == expected
    assert hit[1]-hit[0] == 2*d-1
    assert sum(map(abs, net.values())) == abs(2*d-1)
    assert hit.total() <= 2*s**2 * min(t, 2*radius+1)**2 * abs(2*d-1)
    return hit, counts, +net, crossings


def filled(s, t, radius, bit):
    w = s*t
    labels = outer(w)
    if bit:
        labels[w, 1] = 0
    side = min(t, 2*radius+1)
    mid = (side-1)//2
    col = lambda i: t+i if bit else t-1-i
    # Each shared port is outgoing in its earlier box.
    for i in range(mid):
        x = s*max(col(i), col(i+1))
        labels[x, s//2-1] = bit
        labels[x, s//2] = 1-bit
        y = s*(i+1)
        labels[s*col(mid)+s//2-1, y] = 0
        labels[s*col(mid)+s//2, y] = 1
    for i, j in product(range(side), repeat=2):
        for x, y in product(range(2, s-1), repeat=2):
            labels[col(i)*s+x, j*s+y] = (x+y+2) % 3
    hit, counts, positive, _ = audit(s, t, radius, bit, labels)
    assert positive == {(col(mid), mid): 1}
    assert len(counts) == side**2
    assert all((i >= t) == bit for i, _ in counts)
    core = 2*(s-4)**2 + 4*((s-3)//3)
    assert min(counts.values()) >= core
    assert hit.total() == side**2*core+4*mid+1
    assert abs(hit[1]-hit[0]) == 1


def extremes(s, t, bit):
    w = s*t
    labels = outer(w)
    for y in range(1, w-1):
        labels[w-1, y], labels[w, y] = 0, 1
    if bit:
        labels[w, w-1] = 0
    hit, _, _, length = audit(s, t, 0, bit, labels)
    assert hit == {bit: 1}
    assert length == 2*(w-2)+1+bit
    labels = outer(w)
    if bit:
        labels[w, 1] = 0
    for y in range(3, w, 6):
        labels[w, y], labels[w, y+1] = bit, 1-bit
    hit, counts, _, _ = audit(s, t, 0, bit, labels)
    assert hit == {bit: 1+w//3} and len(counts) == 2*t


if __name__ == "__main__":
    num = strips = 0
    for s, t in ((36, 2), (36, 3), (36, 4), (36, 5), (72, 2), (72, 3)):
        for bit in (0, 1):
            for r in range(t):
                filled(s, t, r, bit)
                num += 1
            extremes(s, t, bit)
            strips += 2
    print("All triangles checked on", num, "coverage boards and", strips, "unanimous boards")
