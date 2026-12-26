"""Finite tests for the seed comparisons and the numerical first-crossing examples."""
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt


def ranks(bits, limit):
    """All coordinatewise increasing integer labels from 0 through limit."""
    a = []
    lower = [[x ^ (1 << i) for i in range(bits) if x >> i & 1]
             for x in range(1 << bits)]

    def visit(x):
        if x == len(lower):
            yield tuple(a)
        else:
            floor = max((a[y] for y in lower[x]), default=0)
            for value in range(floor, limit + 1):
                a.append(value)
                yield from visit(x + 1)
                a.pop()

    yield from visit(0)


def extract(g, v, copies, width, w):
    # High in every unprocessed two-bit block. Minimize over yes inputs.
    word = 4**copies - 1
    for j in range(copies):
        h = v[word]
        block = [word ^ ((3 - y) << (2*j)) for y in range(4)]
        assert all(all(g[x >> (2*i) & 3] for i in range(copies) if i != j)
                   for x in block)
        low = min((x for x in block if g[x >> (2*j) & 3]), key=v.__getitem__)
        if h - v[low] > w:
            word = low
            continue
        shift = max(0, h-w)
        u = [max(0, v[x] - shift) for x in block]
        assert max(u) <= w
        for y, x in enumerate(block):
            for cut in range(1, 2*width + 3):
                assert (2*u[y]+g[y] >= cut) == (2*v[x]+g[y] >= 2*shift+cut)
        return j, shift, min(v[x] for x in block) < shift
    return None


def stopping_test():
    checks = drops = clipped = failures = 0
    for copies, cap in [(2, 1), (2, 2), (2, 3), (3, 1)]:
        # The 3-block full cube has too many arrays. Use disjoint sums there.
        gs = [(0, 0, 0, 1), (0, 1, 1, 1)]
        w = cap // copies
        if copies == 3:
            pool = [tuple(u[(x >> (2*i)) & 3] for x in range(4**copies))
                    for i in range(copies) for u in ranks(2, cap)]
        else:
            pool = ranks(4, cap)
        for v in pool:
            for g in gs:
                j, _a, clipped_here = extract(g, v, copies, cap, w)
                checks += 1
                drops += j > 0
                clipped += clipped_here
                if w:
                    failures += extract(g, v, copies, cap, w-1) is None
    assert drops and clipped and failures
    print("stopping", checks, "after drop", drops, "clipped", clipped,
          "smaller allowance failed", failures)


def mixed(a, b):
    return 2*(a//2 + b//2) + (a & b & 1)


def scores():
    entries = halved = 0
    for w in range(6):
        values = range(2*w + 2)
        for a, b in product(values, repeat=2):
            for j in range(4*w+3):
                actual = any(mixed(x, y) >= j for x in range(a+1) for y in range(b+1))
                assert actual == (mixed(a, b) >= j)
                entries += 1
        for a in values:
            for i in range(w//2 + 1):
                merge = a >= 4*i+3 or (a >= 4*i+1 and not a >= 4*i+2)
                assert merge == (2*(a//4) + a%2 >= 2*i+1)
                halved += 1
    print("parent cut entries", entries, "halved odd cuts", halved)


def memoized():
    # Use the positive dual-rail DNF listing *exact* yes words. A single rail
    # wrong in the decisive direction can change it.
    nodes = checked = repeats = 0
    for bits in range(1, 5):
        words = range(1 << bits)
        for g in ranks(bits, 1):
            for a in range(bits+2):
                for x in words:
                    @cache
                    def clip(b, erased):
                        nonlocal nodes, repeats
                        nodes += 1
                        y = x & ~erased
                        wt = y.bit_count()
                        if b == 0:
                            return int(wt >= a)
                        neg = 0
                        for j in range(bits):
                            repeats += bool(erased >> j & 1)
                            neg |= clip(b-1, erased | (1 << j)) << j
                        raw = any(g[z] and (z & y) == z and (z | neg) == len(g)-1
                                  for z in words)
                        return int(wt >= a+b or (wt >= a and raw))

                    for b in range(bits+1):
                        wt = x.bit_count()
                        assert clip(b, 0) == (wt >= a+b or (wt >= a and g[x]))
                        checked += 1
    print("cached clip outputs", checked, "nodes", nodes, "repeated erasures", repeats)


def numeric():
    stages = first = 0
    for r in range(10, 121):
        K = 1 << r
        T = 6*K-5
        for L in [K, 3*K//2, 2*K-1]:
            D = L//(8*(r+1))
            e = (K*K*D-1)//T
            prev = None
            for q in range(2*r, -1, -1):
                B = 1 << q
                w = (B-1)//T
                if prev is not None:
                    assert w == prev//2
                prev = w
                assert (w == 0) == (q <= r+2)
                if q >= r+3:
                    t = q-r
                    d = D << (r-t)
                    assert d <= e < (w+1)*d
                    assert 3*e < (1 << t)*d
                    if q >= 2*r-3:
                        assert t*d < L
                    stages += 1
        # Rational log profiles before ceiling. Use a common linear start and
        # an endpoint exponent below the DNF cap. No truth about actual optima.
        if r < 32:
            continue
        Z = Fraction(K, 64*(r+1))
        m = (r-1).bit_length()
        smooth = [min(Z, max(1, Fraction((1 << i)*(r-i+1), 16*(r+1))))
                  for i in range(r+1)]
        jump = [1]*m + smooth[m:]
        hidden = [min(a, isqrt(r)) for a in smooth[:m]] + smooth[m:]
        assert all(a <= b <= 2*a for a, b in zip(smooth, smooth[1:]))
        for array in smooth, jump, hidden:
            assert array == sorted(array) and array[0] == 1 and array[-3] == Z
            for i, a in enumerate(array[:-3]):
                assert a <= max(1, Fraction((1 << i)*(r-i), 8*(r+1)))
            for power in (2, 3, 5, 7):
                if array[m] <= power or isqrt(r) <= power:
                    continue
                j = next(i for i, a in enumerate(array) if a > power)
                assert array[j-1] <= power
                if array is jump:
                    assert j == m and array[j-1] == 1
                else:
                    assert array[j] <= 2*power
                first += 1
    print("width schedules", stages, "fixed crossings", first)


if __name__ == "__main__":
    stopping_test()
    scores()
    memoized()
    numeric()
