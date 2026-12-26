"""Exercise the loss identity and the proof by fixing one changed block."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, prod
from random import Random

stats = Counter()
rng = Random(261225)


@cache
def tests(g):
    cells = range(g)
    rows = [
        ([2*int(i == 0) for i in cells], 1),
        ([int(i == 0)+int(i == 1)*4 for i in cells], 2),
        ([2*int(i in (0, 1)) for i in cells], 1),
        ([4*int(i in (0, 1, 2, 4, 8, 15)) for i in cells], 3),
        ([2 if i == 0 else i.bit_count() % 2 for i in cells], 1),
        ([1]*g, 1),
    ]
    for w, b in rows:
        assert 0 <= min(w) <= max(w) <= 2*b
        assert all(w[i]+w[j]+w[k]+w[i ^ j ^ k] <= 4*b
                   for i, j, k in combinations(cells, 3))
    return rows


def cutoff4(f):
    masses = sorted(f, reverse=True)
    u = min(Fraction(sum(masses[k:]), 4-k) for k in range(4))
    assert sum(min(a, u) for a in f) == 4*u
    return u


def loss(f, a, w, b):
    """Scaled by b. Use all pairs, even in directions with no positive pair."""
    g = len(w)
    total = sum(f)
    r = sum(z*x for z, x in zip(w, a)) - b*total
    y0 = sum(z*x*x-b*m*m for z, x, m in zip(w, a, f))
    E = [m-x for m, x in zip(f, a)]
    assert min(E) >= 0
    c = [z*x for z, x in zip(w, a)]
    y, correction, directions = y0, 0, {}
    for d in range(1, g):
        pairs = [(i, i ^ d, w[i]+w[i ^ d]-2*b) for i in range(g) if i < (i ^ d)]
        lam = max(0, max(z for _, _, z in pairs))
        charges = 0
        for i, j, z in pairs:
            h = max(0, z)
            c[i] -= (w[i]-h)*f[j]
            c[j] -= (w[j]-h)*f[i]
            if z > 0:
                assert z == lam and d not in directions
                directions[d] = i
                charges += a[i]*a[j]
                correction += z*E[i]*E[j]
            else:
                assert z <= -lam
                charges -= f[i]*f[j]
                correction += (-lam-z)*f[i]*f[j]
        y += lam*charges
    assert correction >= 0
    assert r*total-y == sum(h*e for h, e in zip(c, E)) - correction
    u = cutoff4(f)
    error = max(0, max(a)-u)
    assert all(h <= z*error for h, z in zip(c, w))
    excess = sum(z*e for z, e in zip(w, E))
    assert r*total-y <= error*excess <= error*(b*total-r)
    if r >= b*error:
        assert r*r <= b*y
        stats["above threshold"] += 1
    stats["strictly above"] += r > b*error
    stats["identity"] += 1
    stats["loss necessary"] += r*total > y
    return r, y0, y


def arbitrary():
    # A positive margin can still have a negative paired score.
    f, a = [3]+[0]*15, [2]+[0]*15
    assert loss(f, a, *tests(16)[0]) == (1, -1, -1)
    # Above the threshold the comparison with r^2 can hold strictly
    # even as the comparison with r times total mass fails.
    assert loss([3, 2]+[0]*14, [2, 2]+[0]*14, *tests(16)[2]) == (3, 3, 11)
    for g in (16, 32):
        for w, b in tests(g):
            for _ in range(30):
                f = [rng.randrange(1, 9) if z > b else rng.randrange(2) for z in w]
                f[rng.randrange(g)] += rng.randrange(120)
                a = [rng.randrange(t+1) for t in f]
                loss(f, a, w, b)


def dominant():
    # Trim a single cell by removing its heaviest words first, then
    # test all shifts and all cap breakpoints of both arrays.
    for f0 in ((9,), (9, 8, 3), (6, 6, 6, 1), (7, 5, 3, 1, 1)):
        for rest in ((), (2,), (1, 1), (2, 3, 1), (2, 4, 1, 1, 1)):
            left = sum(rest)
            if sum(f0) <= left:
                continue
            kept = []
            for x in reversed(f0):
                kept.append(min(x, left))
                stats["partial"] += 0 < left < x
                left -= kept[-1]
            assert left == 0
            f = [sum(f0), *rest] + [0]*(15-len(rest))
            u = cutoff4(f)
            for t in set(f0+rest+tuple(kept))-{0}:
                a = [sum(min(t, x) for x in f0)] + [min(t, x) for x in f[1:]]
                c = [sum(min(t, x) for x in kept)] + a[1:]
                for s, b in tests(16):
                    for shift in range(16):
                        w = [s[i ^ shift] for i in range(16)]
                        old = sum(z*x for z, x in zip(w, a)) - b*sum(f)
                        new = sum(z*x for z, x in zip(w, c)) - 2*b*sum(rest)
                        assert new <= w[0]*max(0, a[0]-u)
                        if f0 == (9,) and rest == (2,) and t == 2 and (s, b) == tests(16)[1] and not shift:
                            assert old == -6*b and new == b
                        stats["rises to positive"] += new > max(0, old)
                        stats["trim"] += 1


def B(j):
    return comb(j, j//2)


def central():
    for r in range(129):
        for v in (0, 1):
            count = sum(comb(r, s)*B(s)*B(r-s) for s in range(v, r+1, 2))
            first, last = (r-v)//2, (r+v)//2
            assert count == (comb(r, first)*comb(r, last) if first >= 0 else 0)
            assert count <= B(r)**2
        assert 2*(r+1)*B(r)**2 >= 4**r


def totals(g, labels, values):
    t = [0]*g
    for i, v in zip(labels, values, strict=True):
        t[i] += v
    return t


def check_cut(sizes, f, t):
    n, g = sum(sizes), 1 << len(sizes)
    words = range(1 << n)
    blocks = [((1 << r)-1) << sum(sizes[:j]) for j, r in enumerate(sizes)]
    labels = [sum((((x & block).bit_count() % 2) << j) for j, block in enumerate(blocks))
              for x in words]
    F = totals(g, labels, f)
    A = totals(g, labels, [min(y, t) for y in f])
    tests_here = tests(g)
    direct = [loss(F, A, w, b) for w, b in tests_here]
    square = prod(B(r)**2 for r in sizes)*max(1, n-1)*t*t
    same = [0]*len(tests_here)
    # For each nonzero difference and chosen block, pool the two
    # orientations of every pair. Use the smaller label as a key.
    pooled = Counter()
    full = Counter()
    for mask in words:
        d = labels[mask]
        m = [(mask & a).bit_count() for a in blocks]
        W = [f[x]*f[x ^ mask] for x in words]
        clipped = [min(y, t*t) for y in W]
        if not d:
            V = totals(g, labels, clipped)
            for j, (w, b) in enumerate(tests_here):
                same[j] += sum(z*x for z, x in zip(w, V))-b*sum(W)
            continue
        for k, block in enumerate(blocks):
            if not (d >> k) & 1:
                continue
            stats["changed block"] += 1
            cost = t*t*prod(B(s)*B(r-s) for j, (s, r) in enumerate(zip(m, sizes)) if j != k)
            # Within a slice, one end of each pair has the fixed parity.
            cap, mass, total = Counter(), Counter(), Counter()
            for x in words:
                a, i = x & block, labels[x]
                key = min(i, i ^ d)
                cap[a, key] += clipped[x]
                mass[a, key] += W[x]
                total[a] += W[x]
                pooled[d, k, key] += clipped[x]
                full[d, k, key] += W[x]
            for (a, key), value in cap.items():
                assert value - (total[a]-mass[a, key]) <= cost
                stats["slice tests"] += 1
    for d in range(1, g):
        pairs = [(i, i ^ d) for i in range(g) if i < (i ^ d)]
        raw = sum(2*F[i]*F[j] for i, j in pairs)
        for k, r in enumerate(sizes):
            if not (d >> k) & 1:
                continue
            if not r:
                assert raw == 0
                continue
            rhs = (1 << (2*r-1))*prod(B(v)**2 for l, v in enumerate(sizes) if l != k)*t*t
            assert rhs <= 4*square
            for i, j in pairs:
                value = full[d, k, i]
                assert value == 2*F[i]*F[j]
                assert 2*A[i]*A[j] <= pooled[d, k, i] <= raw-value+rhs
                stats["pooled pairs"] += 1
    for (r, y0, y), (_, b), v in zip(direct, tests_here, same):
        assert y0 <= v <= b*3*g*square
        assert y <= b*(3*g+4*(g-1))*square
        assert r <= 0 or r**2 <= b*b*g*g*square
    stats["capped systems"] += 1


def run():
    for sizes in ((0,)*4, (1, 0, 0, 0), (2, 0, 0, 0), (1,)*4, (5, 0, 0, 0),
                  (2, 0, 1, 3), (1, 1, 2, 3), (2,)*4, (2, 1, 2, 2, 2)):
        n = sum(sizes)
        words = range(1 << n)
        terms = [1 << i for i in range(n)]
        terms += [a+b for a, b in combinations(terms, 2)]
        coefs = [rng.choice((-2, -1, 1, 2)) for _ in terms]
        dense = [sum(q*(1-2*((x & k).bit_count() % 2)) for q, k in zip(coefs, terms))
                 for x in words]
        shell = [-(x.bit_count()-n//2)**2 for x in words]
        for h in (dense, shell):
            lo, hi = min(h), max(h)
            f = [1 << (y-lo) for y in h]
            for t in sorted({1, 1 << ((hi-lo)//2), max(f)}):
                check_cut(sizes, f, t)
            check_cut(sizes, [int(y == hi) for y in h], 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    central()
    arbitrary()
    dominant()
    run()
    print(dict(sorted(stats.items())))
