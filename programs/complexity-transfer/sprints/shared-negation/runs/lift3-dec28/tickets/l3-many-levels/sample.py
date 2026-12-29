"""Replay two order corrections and the final scalar comparison."""
from itertools import combinations_with_replacement, product
from random import Random


def row(a):
    b = [0]
    for x, y in zip(a, a[1:]):
        b.append(b[-1] + (x > y))
    return b


def exhaustive():
    tried = 0
    for m in range(1, 10):
        for f in product((0, 1), repeat=m):
            d = row(f)
            assert max(d) <= m//2
            for l, u in combinations_with_replacement(range(m), 2):
                assert max(d[l]+f[l], d[u]) == d[u]+min(f[l:u+1])
                tried += 1
    return tried


def scores(f, c, v, a, b, g, l, u):
    # [a,b) is one interval of paddings, g is the marked-group rank.
    w = b-a
    y1 = g + w*(l+u)
    x1 = y1 + sum(f[q+g][l] for q in range(a, b) if l == u)
    y2 = (1+v)*g + sum(c[q+g][u] for q in range(a, b))
    x2 = (1+v)*g + sum(max(c[q+g][u], c[q+g][l]+f[q+g][l]) for q in range(a, b))
    return x1, y1, x2, y2


def tables():
    rng = Random(801)
    tried = 0
    for _ in range(450):
        e, w, m = [rng.randrange(1, 10) for _ in range(3)]
        f = [[rng.randrange(2) for _ in range(m)] for _ in range(e+w)]
        c = list(map(row, f))
        v = max(d[-1] for d in c)
        values = {}
        for g, l, u in product(range(e+1), range(m), range(m)):
            if l > u:
                continue
            z = scores(f, c, v, 0, w, g, l, u)
            for point in ((g-1, l, u), (g, l-1, u), (g, l, u-1)):
                if point in values:
                    assert all(i <= j for i, j in zip(values[point], z))
            values[g, l, u] = z
            tried += 1
    return tried


def price(x, y, step, cap):
    assert 0 <= y <= x <= cap
    h = (cap//step).bit_length()
    flags = [True]
    for i in reversed(range(h)):
        go = any(on and y >= ((2*j+1) << i)*step for j, on in enumerate(flags))
        flags = [on and side for on in flags for side in (not go, go)]
    assert flags.index(True) == y//step and sum(flags) == 1
    return any(on and x >= (j+1)*step for j, on in enumerate(flags))


def sweep():
    rng = Random(70003)
    tried = multi = tails = 0
    # Profiles are abstract, with the stipulated positive hit guarantee.
    # Negative trajectories may change without any height bound.
    for _ in range(2500):
        e = rng.randrange(30)
        t = rng.randrange(1, 171)
        m = rng.randrange(1, 30)
        g = rng.randrange(e+1)
        pos = rng.randrange(2)
        f = [[rng.randrange(2) for _ in range(m)] for _ in range(e+t+1)]
        if pos:
            h = rng.randrange(1, min(9, m)+1)
            allowed = sorted(rng.sample(range(m), h))
        else:
            h = rng.randrange(1, 8)
            allowed = list(range(m))
        bs = sorted(rng.choices(allowed, k=t+1))
        if not pos:
            for q, v in enumerate(bs):
                f[g+q][v] = 0
        good = sum(f[g+q][v] for q, v in enumerate(bs))
        if pos and not good:
            continue
        loss = rng.randint(1, good if pos else t+1)
        step = (loss+1)//2
        width = max(1, loss//(2*h))
        multi += width > 1
        tails += (t+1) % width != 0
        c = list(map(row, f))
        v = max(z[-1] for z in c)
        bins = []
        for a in range(0, t+1, width):
            b = min(t+1, a+width)
            bins.append(scores(f, c, v, a, b, g, bs[a], bs[b-1]))
        j = len(bins)
        cap1 = j*e + (2*m-1)*(t+1)
        cap2 = (v+1)*(j*e + t+1)
        x, y, xx, yy = map(sum, zip(*bins))
        assert x-y == 0 == xx-yy if not pos else min(x-y, xx-yy) >= step
        assert price(x, y, step, cap1) == price(xx, yy, step, cap2) == pos
        tried += 1
    return tried, multi, tails


if __name__ == '__main__':
    print("row comparisons", exhaustive(), "ordered entries", tables())
    print("trajectories, wide intervals, short tails", sweep())
