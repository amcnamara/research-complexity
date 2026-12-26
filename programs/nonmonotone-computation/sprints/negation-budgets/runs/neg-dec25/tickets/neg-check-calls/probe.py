"""Independent exhaustive controls for the signed-call comparison.

A packed bit position is a *pair* of ordered rail tuples. Simulate binary
gates on two signs, never reconstructing the negative answer by assuming a
valid Boolean input. The counting control separately allows every support.
"""

from fractions import Fraction
from functools import reduce
from math import comb
from operator import and_, or_


def meet(x, y):
    return x[0] & y[0], x[1] | y[1]


def join(x, y):
    return x[0] | y[0], x[1] & y[1]


def invert(x):
    return x[1], x[0]


def thresholds(xs):
    # The j-th entry, numbered from 1, tests whether the weight is at least j.
    row = [xs[0]]
    for x in xs[1:]:
        row = ([join(x, row[0])] +
               [join(b, meet(a, x)) for a, b in zip(row, row[1:])] +
               [meet(x, row[-1])])
    return row


def guarded(xs, target, priority):
    clash = reduce(join, (meet(x, invert(x)) for x in xs))
    covered = reduce(meet, (join(x, invert(x)) for x in xs))
    if priority:
        return join(clash, meet(covered, target))
    return meet(covered, join(clash, target))


def rails(n):
    # Each ternary digit codes 00, 01, 11 respectively at one wire.
    all_rows = (1 << (3 ** (2*n))) - 1
    lower, upper = [], []
    for i in range(2*n):
        step = 3 ** i
        repeat = all_rows // ((1 << (3*step)) - 1)
        lower.append((((1 << step) - 1) << (2*step)) * repeat)
        upper.append((((1 << (2*step)) - 1) << step) * repeat)
    return (list(zip(lower[:n], lower[n:])),
            list(zip(upper[:n], upper[n:])), all_rows)


def layers(n):
    return [[z for z in range(1 << n) if z.bit_count() == a] for a in range(n+1)]


def test_gates(n):
    words = layers(n)
    u, v, all_rows = rails(n)
    exact_u = reduce(and_, (p ^ r for p, r in u))
    exact_v = reduce(and_, (p ^ r for p, r in v))
    common = exact_u & exact_v
    assert common.bit_count() == 2**n
    hu, hv = thresholds(u), thresholds(v)
    cases = reversals = unguarded = 0
    for a in range(n):
        for b in range(a+1, n+1):
            for x in words[a]:
                ix = [i for i in range(n) if x >> i & 1]
                # Ordinary tautology if the empty product is needed.
                cone = (reduce(meet, (u[i] for i in ix)) if ix
                        else join(u[0], invert(u[0])))
                contains = reduce(and_, (v[i][0] for i in ix), all_rows)
                for y in words[b]:
                    if x & ~y:
                        continue
                    iy = [i for i in range(n) if not y >> i & 1]
                    escape = (reduce(join, (v[i] for i in iy)) if iy
                              else meet(v[0], invert(v[0])))
                    escapes = reduce(or_, (u[i][0] for i in iy), 0)
                    for m in range(a+1, b+1):
                        f = join(hu[m-1], cone)
                        g = meet(hv[m-1], escape)
                        low = contains & ~hv[m-1][0]
                        high = hu[m-1][0] & ~escapes
                        free = all_rows ^ (low | high)
                        unguarded += (f[0] & ~g[0] & free).bit_count()
                        for mode in (False, True):
                            l = guarded(u, f, mode)
                            r = guarded(v, g, mode)
                            assert (l[0] ^ f[0]) & exact_u == 0
                            assert (r[0] ^ g[0]) & exact_v == 0
                            assert (l[0] ^ l[1]) & exact_u == exact_u
                            assert (r[0] ^ r[1]) & exact_v == exact_v
                            assert l[1] & ~r[1] == 0
                            drops = l[0] & ~r[0]
                            assert drops & ~common == 0
                            assert drops & free == 0
                            reversals += drops.bit_count()
                            cases += all_rows.bit_count()
    assert reversals > 0
    # At n=1 the empty cone and escape are implemented by complementary literals.
    assert (unguarded == 0) == (n == 1)
    return cases, reversals, unguarded


def test_stars(n):
    # Maximize charge over *all* positive supports, including inexact queries.
    words = layers(n)
    checks = 0
    for a in range(n):
        for b in range(a+1, n+1):
            for m in range(a+1, b+1):
                for y in words[b]:
                    below = [x for x in words[a] if x & ~y == 0]
                    assert len(below) == comb(b, a)
                    top = max(sum(x & ~p == 0 for x in below)
                              for layer in words[:m] for p in layer)
                    assert top == comb(m-1, a)
                    checks += 1
                for x in words[a]:
                    above = [y for y in words[b] if x & ~y == 0]
                    assert len(above) == comb(n-a, b-a)
                    top = max(sum(p & ~y == 0 for y in above)
                              for layer in words[m:] for p in layer)
                    assert top == comb(n-m, b-m)
                    checks += 1
    return checks


def ratio(n, a, b, m):
    return (Fraction(comb(m-1, a), comb(b, a)) +
            Fraction(comb(n-m, b-m), comb(n-a, b-a)))


def test_adaptive():
    # A common response can steer both runs to a new exact word. On unequal
    # responses each endpoint separately uses its own two signs as selectors.
    words = layers(4)
    for low in (True, False):
        m = 2 if low else 3
        first, second = (1, 2) if low else (7, 11)
        pairs = ([(x, 7) for x in words[1] if x & ~7 == 0] if low else
                 [(1, y) for y in words[3] if 1 & ~y == 0])

        def run(endpoint, left):
            z = first
            replies = []
            for _ in range(2):
                xs = [(z >> i & 1, 1 - (z >> i & 1)) for i in range(4)]
                h = thresholds(xs)[m-1]
                if left:
                    f = join(h, reduce(meet, (xs[i] for i in range(4) if endpoint >> i & 1)))
                else:
                    f = meet(h, reduce(join, (xs[i] for i in range(4) if not endpoint >> i & 1)))
                p, r = guarded(xs, f, True)
                replies.append(p)
                repeat, advance = (p, r) if low else (r, p)
                # Every next positive and negative rail is a monotone selector.
                z = (first * repeat) | (second * advance)
                assert ((15 ^ first) * repeat) | ((15 ^ second) * advance) == 15 ^ z
            return replies

        drops = []
        for x, y in pairs:
            l, r = run(x, True), run(y, False)
            drops.append(tuple(p > s for p, s in zip(l, r)))
        assert sorted(drops) == [(False, False), (False, True), (True, True)]
        # One new drop among the two surviving edges, or 1/3 of all edges.
        assert sum(not p and s for p, s in drops) == 1
        assert sum(not p for p, s in drops) == 2


def test_center():
    checks = 0
    for n in range(4, 257, 2):
        a = n // 2
        for d in range(1, n//4 + 1):
            r = [ratio(n, a, a+d, a+t) for t in range(1, d+1)]
            k = (d+1)//2
            assert r[k-1] <= 2 * Fraction(2*d, n)**k
            # The exponent is controlled by the shorter of the two products.
            assert max(min(t, d+1-t) for t in range(1, d+1)) == k
            checks += 1
    assert ratio(8, 4, 6, 5) == Fraction(17, 30)
    assert ratio(8, 4, 6, 6) == Fraction(1, 2)
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    totals = [test_gates(n) for n in range(1, 6)]
    print("ordered cases, guarded drops, unguarded unpaid drops:",
          *(sum(column) for column in zip(*totals)))
    print("endpoint maxima:", sum(test_stars(n) for n in range(1, 8)))
    test_adaptive()
    print("adaptive controls: both 1/2 conditional, 1/3 unconditional new drops")
    print("central widths:", test_center())
