"""Check both the signed circuit and an independent max-of-convex-functions formula.

All values returned by graph and reference are doubled to avoid rounding.
"""
from itertools import combinations, product
from random import Random

from check import banks, bits, prices, support


def pos(a):
    return max(a, 0)


def plus(values):
    return sum(pos(v) for v in values)


def row_product(rows, z, h, corrupt):
    """One simultaneous call at homogeneous height h. Corrupt only incomplete rows."""
    result = []
    for i, row in enumerate(rows):
        flag = [min(h, pos(t)) for t in row]
        defect = sum(min(f, h-f) for f in flag)
        output = []
        for b, col in enumerate(zip(*z)):
            term = sum(pos(v+2*f-h)-pos(2*f-h) for f, v in zip(flag, col))
            output.append(term + (-1)**(i+b)*corrupt*defect)
        result.append(output)
    return result


def graph(groups, w, corrupt=0):
    s, x, y = groups
    z = [[w[a, b] for b in y] for a in x]
    h = sum(abs(v) for line in z for v in line)
    u, v = ([[w[a,]+w[j, a] for a in bank] for j in s] for bank in (x, y))
    left = row_product(u, z, h, corrupt)
    right = row_product(v, list(zip(*z)), h, corrupt)
    t = max(w[e] for e in combinations(s, 2))
    inactive = 2*(plus(w[a,] for a in x+y)+plus(w[e] for e in product(x, y)))
    inactive += len(s)*(len(s)-1)*pos(t)
    inactive += plus(2*(w[j,]+plus(w[j, a] for a in x+y))+min(t, 0) for j in s)
    values = [inactive]
    for j in s:
        base = plus(u[j])+plus(v[j])
        r, k = min(map(abs, u[j])), min(map(abs, v[j]))
        guard = 2*base-r-k+8*h
        f = plus(u[j])+plus(a+b for a, b in zip(v[j], left[j]))
        g = plus(v[j])+plus(a+b for a, b in zip(u[j], right[j]))
        fx = min(f, base-h+pos(r-h))
        fy = min(g, base-h+pos(k-h))
        values.append(2*w[j,]+max(guard, 2*fx, 2*fy))
    return max(values)


def reference(groups, w):
    s, x, y = groups
    pairs = list(combinations(s, 2))
    t = max(w[e] for e in pairs)
    free = plus(w[a,] for a in x+y)+plus(w[e] for e in product(x, y))
    h = sum(abs(w[e]) for e in product(x, y))

    def inactive(z):
        score = sum(w[j,]+plus(w[j, a] for a in x+y) for j in s if z[j])
        r = sum(z)
        return 2*(free+score)+r*t+(2*len(pairs)-r)*pos(t)

    def relaxed(j, bank):
        u = [w[a,]+w[j, a] for a in bank]
        return max(a+2*plus(u[:i]+u[i+1:]) for i, a in enumerate(u))

    # With support included, the two displayed upper guards suffice.
    return max(2*support(groups, w)[0],
               max(map(inactive, bits(len(s)))),
               max(2*w[j,]+relaxed(j, x)+relaxed(j, y)+8*h for j in s))


def check(groups, w, contact=False):
    a = reference(groups, w)
    assert a == graph(groups, w)
    assert a == graph(groups, w, 1000) == graph(groups, w, -1000)
    if contact:
        assert a == 2*support(groups, w)[0]
    return a


def run():
    rng = Random(397)
    near = arbitrary = chords = 0
    for p, m in ((2, 2), (3, 2), (2, 3)):
        g = banks(p, m)
        s, x, y = g
        for profile in product(product((x, y), bits(m)), repeat=p):
            w = prices(g, profile, 4096)
            h, win = support(g, w)
            assert h == 4096 and len(win) == p*2**m
            assert check(g, w, True) == 8192
            check(g, {e: a+rng.randrange(-2, 3) for e, a in w.items()}, True)
            near += 2
        for i in range(1024):
            w = {e: rng.randrange(-13, 14) for e in w}
            if i % 2 == 0:
                for e in product(x, y):
                    w[e] = 0
                w[x[0], y[0]] = i % 5
            if i < 32:
                # Boundary u = H and u = 3H for alternating banks.
                h = sum(abs(w[e]) for e in product(x, y))
                for j in s:
                    for b, bank in enumerate((x, y)):
                        for a in bank:
                            w[j, a] = (1+2*((b+i+j) % 2))*h*(-1)**a-w[a,]
            f = check(g, w)
            assert graph(g, {e: 7*v for e, v in w.items()}) == 7*f
            if i:
                assert check(g, {e: v+prev[e] for e, v in w.items()}) <= f+last
                chords += 1
            prev, last = w, f
            arbitrary += 1
        w = dict.fromkeys(w, 0)
        w[x[0], y[0]] = 1
        assert check(g, w) == 8 and support(g, w)[0] == 1
    print("centers and perturbations", near, "global", arbitrary, "sums", chords)


if __name__ == "__main__":
    run()
