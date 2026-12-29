"""Replay small mixed lists, sparse projections and pruning in exact arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import product
from face_check import cube, zero_width


def subsets(mask):
    z = mask
    while True:
        yield z
        if not z:
            break
        z = (z-1) & mask


def alt(f, free, a):
    return sum((-1)**w.bit_count() * ((f >> (a | w)) & 1)
               for w in subsets(free))


def patterns(n, f, cubes):
    # A deterministic, generally mixed-polarity list. Start with two
    # products, repair by expansion in masks with orientation f mod 2^n.
    a = f % (1 << n)
    used = set()
    left = f

    def toggle(box):
        nonlocal left
        left ^= box[2]
        used.symmetric_difference_update([box])

    toggle(cubes[(f+1) % len(cubes)])
    toggle(cubes[(3*f+2) % len(cubes)])
    for c in cubes:
        fixed, pins, _ = c
        if (a ^ pins) & fixed:
            continue
        if left >> (a ^ ((1 << n)-1) ^ fixed) & 1:
            toggle(c)
    assert left == 0
    return [(mask, value) for mask, value, _ in used if mask]


def boxes(X, Y, terms, q):
    # Different members can prescribe opposite bits in Y. Keep the
    # sequence unless the pins clash on X.
    for seq in product(terms+[(0, 0)], repeat=q):
        mask = value = 0
        for support, bits in seq:
            if mask & support & X & (value ^ bits):
                break
            mask |= support
            value |= bits
        else:
            if mask & Y == Y:
                yield mask & X, value & X


def verify(f, X, Y, masks, k, stats):
    t = len(masks)
    max_missing = max(((X ^ m).bit_count() for m, _ in masks), default=0)
    delta = Fraction(max_missing, k+1)
    for a in subsets(X):
        if alt(f, Y, a):
            assert any(a & mask == value for mask, value in masks)
    stats['projections'] += 1

    def cut(S, a, live):
        val = alt(f, Y | S, a)
        u = len(live)
        if not live:
            assert all(not alt(f, Y, a | w) for w in subsets(S))
            assert val == 0
            stats['discarded'] += 1
            return 0, 0
        if S.bit_count() <= k:
            stats['kept'] += 1
            stats['extra'] += any(not alt(f, Y, a | w) for w in subsets(S))
            return 1, abs(val)
        choices = [1 << i for i in range(S.bit_length()) if S >> i & 1]
        i = min(choices, key=lambda b: sum(not m & b for m, _ in live))
        low = [(m, b) for m, b in live if not b & i]
        high = [(m, b) for m, b in live if b & i or not m & i]
        assert len(low)+len(high) <= (1+delta)*u
        assert len(low)**2 + len(high)**2 <= (1+delta**2)*u**2
        c, v = cut(S ^ i, a, low)
        d, w = cut(S ^ i, a | i, high)
        assert abs(val) <= (c+d)*max(v, w)
        stats['splits'] += 1
        return c+d, max(v, w)

    count, bound = cut(X, 0, masks)
    assert count <= t**2*(1+delta**2)**X.bit_count()
    assert abs(alt(f, X | Y, 0)) <= count*bound


def tables(n, stats):
    N = 1 << n
    top = (1 << N)-1
    cubes = sorted((cube(n, p) for p in product(range(3), repeat=n)),
                   key=lambda c: c[0].bit_count())
    for f in range(top+1):
        terms = patterns(n, f, cubes)
        h = zero_width(f, top, cubes)
        clauses = [m for m, _, b in cubes if not b & f and m.bit_count() <= h]
        for Y in range(N):
            X = N-1-Y
            q = max(((m & Y).bit_count() for m in clauses), default=0)
            masks = list(boxes(X, Y, terms, q))
            verify(f, X, Y, masks, X.bit_count()//2, stats)


def sizes():
    # Exact log thresholds t=4v. Include profiles near the cutoff and
    # close to the maximum admissible ratio t/H.
    count = 0
    for v in range(2, 82):
        t, R = 4*v, 1 << v
        for H in (t, t+1, 5*t+3, 50*t+7):
            for lam in (1, 3, 29):
                B = H*lam
                n = B*R**4
                k = (4*H+t-1)//t
                assert k*t >= 4*H and 2*k*lam*t <= 10*B
                cap = Fraction(12*B*R, t)
                assert Fraction(1, 16)+Fraction(2, 3)+Fraction(1, 4) < 1
                delta = cap / Fraction(n, 2*R)
                assert n*delta**2 == Fraction(576*B, t*t)
                assert 4*k*lam+2*n*delta**2 <= Fraction(164*B, t)
                assert 8*(1+3*v) <= 7*t
                count += 1
    return count


if __name__ == '__main__':
    stats = Counter()
    for dim in range(4):
        tables(dim, stats)
    print(dict(stats))
    print('scale triples', sizes())
