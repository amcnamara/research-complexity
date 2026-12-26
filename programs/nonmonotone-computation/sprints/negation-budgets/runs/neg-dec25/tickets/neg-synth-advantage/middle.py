"""Finite guard and comparison tests on positive cofactors and fair bits."""
from itertools import product, combinations_with_replacement as multisets


def increasing(n):
    words = range(1 << n)
    for bit in product(range(2), repeat=len(words)):
        if all(bit[x] <= bit[x | (1 << i)] for x in words for i in range(n)):
            yield bit


def gap(n, f, guards, ones, H, interval):
    # Means in units of 1/H. Check both sides of (8) and all hits
    # of the common threshold, including correct answers between them.
    words = range(1 << n)
    W = min((2*ones[x]-H)*(2*f[x]-1) for x in words)
    assert W > 0
    q = [a+b for a, b in zip(guards, ones)]
    spans = [[] for _ in range(2*H+1)]
    total = bound = 0
    for j in interval:
        pos = [x for x in words if f[x] and x.bit_count() >= j]
        neg = [x for x in words if not f[x] and x.bit_count() <= j]
        d = max([0]+[guards[z]-guards[x] for x in pos for z in neg])
        l = max([0]+[q[z] for z in neg])
        u = min([2*H]+[q[x] for x in pos])
        assert max(0, u-l) >= max(0, W-d)
        total += max(0, u-l)
        bound += max(0, W-d)
        for t in range(l+1, u+1):
            spans[t].append(j)
    assert sum(map(len, spans)) == total
    assert 2*H*max(map(len, spans)) >= total
    for t, hits in enumerate(spans):
        if hits:
            assert all((q[x] >= t) == f[x] for x in words
                       if hits[0] <= x.bit_count() <= hits[-1])
    return total, bound


def small():
    pos = list(increasing(2))
    states = set()
    for g, A, D in product(pos, repeat=3):
        if all(a <= d for a, d in zip(A, D)):
            states.add((g, tuple(a if u else d for u, a, d in zip(g, A, D))))
    used = 0
    for law in multisets(sorted(states), 3):
        guards, answers = zip(*law)
        sums = tuple(map(sum, zip(*answers)))
        f = tuple(int(v >= 2) for v in sums)
        if f in pos:
            gap(2, f, list(map(sum, zip(*guards))), sums, 3, range(3))
            used += 1
    return len(states), used


def mix(z, g, lo, hi):
    # Build the two positive parts, then evaluate both with ONE
    # complement. The same neutral pair a,b serves both selectors.
    guards = ones = pivot = 0
    for a, b, u, v, r, s in product(range(2), repeat=6):
        inner_g = (u & v) | (u & g) | (v & z)
        outer_g = (r & s) | (r & inner_g) | (s & z)
        def answer(flag):
            y0 = (flag & hi) | lo
            neutral = (a & z) | (b & flag)
            inner_y = (u & v) | (u & y0) | (v & neutral)
            return (r & s) | (r & inner_y) | (s & neutral)
        out = answer(1-outer_g)
        if not r and s and not a and b:
            assert out == 1-z
        pivot += answer(0) != answer(1)
        guards += outer_g
        ones += out
    assert guards == 4*(5+g+5*z)
    assert ones == 30+4*(lo if g else hi)
    assert pivot >= 4
    return guards, ones


def compare():
    table = {(z, g, a, d): mix(z, g, a, d)
             for z, g in product(range(2), repeat=2)
             for a, d in ((0, 0), (0, 1), (1, 1))}
    checked = 0
    n = 8
    middle = range(3, 6)
    all_bits = (1 << n)-1
    f = [int(x & 1 or (x | 1) == all_bits) for x in range(1 << n)]
    for p in range(5, 11):
        K = 1 << p
        H = 2*K
        w = 32
        e = K-w//2
        # Switch (2) at rank zero, then both selector stages.
        old = []
        gs = []
        ys = []
        for x in range(1 << n):
            counts = [table[(x >> 1 & 1, 0, int(z+w*f[x] >= 2*H-e),
                             int(z+w*f[x] >= H-e))] for z in range(H)]
            g, y = map(sum, zip(*counts))
            gs.append(g)
            ys.append(y)
            assert (2*y-64*H)*(2*f[x]-1)*K == 64*H
            old.append(e+w*f[x])
            checked += 1
        assert gap(n, f, [0]*len(f), old, H, middle) == (3*w, 3*w)
        assert gap(n, f, gs, ys, 64*H, middle) == (0, 0)
    return len(table)*64, checked


if __name__ == '__main__':
    print('guard/output pairs and three-draw increasing majorities', small())
    print('selector states and all-essential data words', compare())
