"""One mixed hinge per selector and edge. Exact integer tests."""
from itertools import product
from random import Random

from check import banks, bits, prices, support
from majorant import plus, pos


def signal(w, h, m):
    cutoff = (m+1)*h
    return min(h, pos(w-cutoff))-min(h, pos(-w-cutoff))


def active(x, y, z):
    m = len(x)
    h = sum(abs(v) for row in z for v in row)
    a, b = ([signal(w, h, m) for w in side] for side in (x, y))
    c, d = list(map(pos, a)), list(map(pos, b))
    table = [[pos(z[i][j]+a[i]+b[j])-c[i]-d[j]
              for j in range(m)] for i in range(m)]
    assert all(abs(v) <= h+abs(u) for row, line in zip(table, z) for v, u in zip(row, line))
    xx = [u+sum(row) for u, row in zip(x, table)]
    yy = [v+sum(col) for v, col in zip(y, zip(*table))]
    assert all((u > 0) == (w > 0) for u, w, t in zip(x+y, xx+yy, a+b) if t)
    f = plus(xx)+plus(yy)-sum(map(sum, table))
    base = plus(x)+plus(y)
    assert f <= base+h
    u, v = min(map(abs, x)), min(map(abs, y))
    guard = 2*base-u-v+2*(m+3)*h
    return f, guard, max(u, v) >= (m+2)*h


def compare(x, y, z):
    # Independent exhaustive test at a single label.
    true = max(sum(a*b for a, b in zip(x+y, r+s)) +
               sum(a*b*v for a, row in zip(r, z) for b, v in zip(s, row))
               for r, s in product(bits(len(x)), repeat=2))
    f, guard, strong = active(x, y, z)
    assert not strong or f == true
    assert max(guard, 2*f) == max(guard, 2*true)
    return int(strong), int(f != true)


def center_test():
    count = 0
    for p, m in ((2, 1), (2, 2), (3, 2), (2, 3)):
        s, x, y = groups = banks(p, m)
        rng = Random(227+p*m)
        for profile in product(product((x, y), bits(m)), repeat=p):
            w = prices(groups, profile, 4096)
            perturbed = {e: v+rng.randrange(-2, 3) for e, v in w.items()}
            for price in (w, perturbed):
                z = [[price[i, k] for k in y] for i in x]
                scores = []
                for j in s:
                    u, v = ([price[i,]+price[j, i] for i in bank] for bank in (x, y))
                    f, guard, _ = active(u, v, z)
                    assert guard < 2*f
                    scores.append(f+price[j,])
                assert max(scores) == support(groups, price)[0]
                count += 1
    return count


def run():
    # Include full thresholds, partial ramps on both banks, both signs and ties.
    grid = (0, 1, 6, 7, 8, 9, -1, -6, -7, -8, -9)
    count = strong = missing = 0
    for z in (((1, 0), (0, -1)), ((0, 2), (0, 0)), ((0, 0), (0, 0))):
        for w in product(grid, repeat=4):
            ok, diff = compare(w[:2], w[2:], z)
            count += 1
            strong += ok
            missing += diff
    rng = Random(733)
    for m in (2, 3, 4):
        for trial in range(512):
            z = [[rng.randint(-3, 3) for _ in range(m)] for _ in range(m)]
            h = sum(abs(t) for row in z for t in row)
            w = [rng.choice((-1, 1))*rng.choice((0, 1, (m+1)*h, (m+1)*h+h//2,
                                                 (m+2)*h, (m+2)*h+1))
                 for _ in range(2*m)]
            if trial % 2:
                for i in range(m):
                    w[i] = rng.choice((-1, 1))*(m+2)*h
            ok, diff = compare(w[:m], w[m:], z)
            count += 1
            strong += ok
            missing += diff
    print("label scores", count, "reliable", strong, "inexact before guard", missing)
    print("centers and perturbations", center_test())


if __name__ == "__main__":
    run()
