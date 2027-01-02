"""Read the high layer before the defect. Exact, deterministic controls."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import controls


def inc(y, i, j, value):
    y[i][j] += value
    y[j][i] += value


def choose(f, h):
    return comb(f, h) if 0 <= h <= f else 0


def center(k, markers, fillers, axes):
    f, r = len(fillers), k//3
    z = [[0]*k for _ in range(k)]
    for size in range(1, 5):
        for sub in combinations(set(range(k))-fillers, size):
            a = set(sub)
            p = [(len(a & u), len(a & v)) for u, v in axes]
            lo = len(markers & a)+sum(min(t) for t in p)
            hi = len(markers & a)+sum(max(t) for t in p)
            if not 1 <= lo <= hi <= 2:
                continue
            for i, j in combinations(a, 2):
                inc(z, i, j, choose(f, r-size))
            for i, j in product(a, fillers):
                inc(z, i, j, choose(f-1, r-size-1))
            for i, j in combinations(fillers, 2):
                inc(z, i, j, choose(f-2, r-size-2))
    return z


def layouts(h):
    k, r = len(h), len(h)//3
    classes = {frozenset(j for j in range(k)
                         if all(h[i][u] == h[j][u] for u in range(k) if u not in (i, j)))
               for i in range(k)}
    for markers, fillers in product(classes, repeat=2):
        f = len(fillers)
        if markers == fillers or f < r+2 or len(markers) < 2:
            continue
        c2, c3 = choose(f, r-2), choose(f, r-3)
        labels = set(range(k))-markers-fillers
        marker = min(markers)
        b = {v: Q(h[marker][v]-c2, c3) for v in labels}
        if any(u.denominator != 1 or u <= 0 for u in b.values()):
            continue
        axes = []
        rest = set()
        for a in classes-{markers, fillers}:
            if len(a) == 2 and b[min(a)] == 1 and h[min(a)][max(a)] > c3:
                axes.append(({min(a)}, {max(a)}))
            else:
                rest.add(a)
        while rest:
            a = min(rest, key=min)
            rest.remove(a)
            mates = [t for t in rest if len(t) == b[min(a)] and b[min(t)] == len(a)]
            if not mates:
                break
            t = max(mates, key=lambda s: h[min(a)][min(s)])
            rest.remove(t)
            axes.append((a, t))
        if sum(len(u)+len(v) for u, v in axes) != len(labels):
            continue
        if center(k, markers, fillers, axes) == h:
            yield markers, fillers, axes


def loss(y, s):
    r = len(y)//3
    return (Q(sum(map(sum, y)), r*(r-1)) - Q(sum(sum(y[v]) for v in s), r-1)
            + sum(y[i][j] for i, j in combinations(s, 2)))


def word(layout, bits):
    out = set(layout[0])
    for a, t in zip(layout[2], bits):
        out.update(a[t])
    return out


def inspect(y):
    k = len(y)
    b = 1 << ((k//3)**3)
    h = [[(v+b**14//2)//(b**14) for v in row] for row in y]
    rem = [[u-v*b**14 for u, v in zip(x, z)] for x, z in zip(y, h)]
    assert min(map(min, y)) >= 0
    assert 4*sum(abs(u) for row in rem for u in row) < b**14
    for layout in layouts(h):
        def value(s):
            return loss(rem, word(layout, (int(i in s) for i in range(len(layout[2])))))
        c = value(set())
        coeff = [value({i})-c for i in range(len(layout[2]))]
        if all(value({i, j}) == c+coeff[i]+coeff[j] for i, j in combinations(range(len(coeff)), 2)):
            minimum = c+sum(min(0, w) for w in coeff)
            minimizer = word(layout, [int(w < 0) for w in coeff])
            return minimum, minimizer
    raise AssertionError("no recovered affine restriction")


def trial(r, a, sizes, exhaustive=False):
    k, b = 3*r, 1 << (r**3)
    rng = Random(91+k+a)
    labels = rng.sample(range(k), k)
    markers = set(labels[:a])
    at, axes = a, []
    for p, n in sizes:
        axes.append((set(labels[at:at+p]), set(labels[at+p:at+p+n])))
        at += p+n
    fillers = set(labels[at:])
    assert len(fillers) >= r+2
    layout = (markers, fillers, axes)
    h = center(k, *layout)
    if exhaustive:
        allcuts = [word(layout, t) for t in product(range(2), repeat=len(axes))]
        full = [[0]*k for _ in range(k)]
        for u in combinations(range(k), r):
            if all(len(set(u) & s) in (1, 2) for s in allcuts):
                for i, j in combinations(u, 2):
                    inc(full, i, j, 1)
        assert full == h
    y = [[n*b**14 for n in row] for row in h]

    def trade(u, v, f, g, w):
        for i, j, sign in [(u, v, 1), (f, g, 1), (u, g, -1), (f, v, -1)]:
            inc(y, i, j, sign*w)

    u, v = sorted(markers)[:2]
    f, g = sorted(fillers)[:2]
    x = [rng.randrange(2) for _ in axes]
    for (s, t), z in zip(axes, x):
        trade(u, min(s if z else t), f, g, b**11)
    original = [sum(row) for row in y]
    tie = [row[:] for row in y]
    for sign in (0, -1, 1):
        y = [row[:] for row in tie]
        trade(u, v, f, g, sign)
        bitdiff = 0
        for i, j in combinations(range(k), 2):
            z = tie[i][j]
            c = 2 << ((i+j) % (r+2))
            d = y[i][j]-z
            pos, neg = z+c+max(0, d), c+max(0, -d)
            d0 = comb(k, 2)
            assert pos-neg == y[i][j] and pos.bit_length() <= d0*d0*(d0+1)//4
            bitdiff += (pos ^ (z+c)).bit_count() + (neg ^ c).bit_count()
        assert bitdiff == 4*abs(sign) and original == [sum(row) for row in y]
        best, selected = inspect(y)
        assert best == sign and selected == word(layout, x)
        assert loss(y, selected) == sign
        if exhaustive:
            assert min(loss(y, {i for i in range(k) if (mask >> i) & 1})
                       for mask in range(1 << k)) == sign


def shared():
    laws = [{frozenset(2*i+v for i, v in enumerate(t)): Q(1, 4)
             for t in product(range(2), repeat=3) if sum(t) % 2 == b} for b in (0, 1)]
    assert controls.moments(laws[0], 9) == controls.moments(laws[1], 9)
    values = []
    for law in laws:
        _, z = controls.moments(law, 9)
        y = [[0]*9 for _ in range(9)]
        for (i, j), v in z.items():
            inc(y, i, j, 4*v)
        values.append(min(loss(y, {i for i in range(9) if mask >> i & 1}) for mask in range(512)))
    assert values == [0, 0]
    tie, bad, free = [controls.block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2))]
    assert min(controls.table(tie).values()) == 0
    assert min(controls.table(free).values()) == Q(1, 16)
    for depth in (0, 1, 37, 257, 2048):
        eps = Q(1, 2**depth)
        pairs = tuple(a+eps*(b-a) for a, b in zip(tie, bad))
        assert min(controls.table(pairs).values()) == -eps/8


if __name__ == "__main__":
    shared()
    print("Parity pair identity, tie, five strict signs and free minimum checked")
    tests = [(4, 2, [(1, 1), (1, 1)]), (5, 2, [(2, 1), (1, 2)]),
             (9, 3, [(1, 1), (2, 1), (1, 2), (2, 2)]),
             (15, 4, [(3, 3), (1, 3), (1, 3), (2, 1), (1, 2)]),
             (16, 4, [(1, 1)]*4), (20, 8, [(4, 1)]*4)]
    for data in tests:
        trial(*data, exhaustive=data[0] <= 5)
    print("Three signs on", len(tests), "relabelings. Two all-cut checks for each sign.")
