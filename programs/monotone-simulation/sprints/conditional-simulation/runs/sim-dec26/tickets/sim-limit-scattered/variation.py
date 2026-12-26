"""Exact finite tests of the off-coordinate multiplier and leaf shift."""
from fractions import Fraction as Q
from itertools import product
from math import comb

n = 5
words = list(product(range(2), repeat=n))
masks = words
coords = range(n)


def transcript(x):
    a, b, c, d, _ = x
    u = c or (a and b)
    v = d or (a and not u)
    return u, v


def output(x):
    u, v = transcript(x)
    return int((not u and sum(x) >= 2) or (u and not v and x[4]) or sum(x) == n)


def flip(x, i, bit):
    return x[:i] + (bit,) + x[i+1:]


delta = {(x, i): output(flip(x, i, 1)) - output(flip(x, i, 0))
         for x in words for i in coords}
pivot = {(x, i): transcript(flip(x, i, 1)) != transcript(flip(x, i, 0))
         for x in words for i in coords}


def read(x, mask):
    live = {i for i in coords if mask[i]}
    cell = [z for z in words if all(x[i] == z[i] for i in coords if i not in live)]
    asked = []
    while len(set(map(transcript, cell))) > 1:
        i = min(i for i in live if any(pivot[z, i] for z in cell))
        asked.append(i)
        live.remove(i)
        cell = [z for z in cell if x[i] == z[i]]
    assert len(cell) == 2**len(live)
    assert all(output(z) <= output(flip(z, i, 1)) for z in cell for i in live)
    return tuple(asked)


def check_masks():
    queries = {(x, m): read(x, m) for x in words for m in masks}
    mark = {}
    for x in words:
        for i in coords:
            z = flip(x, i, 1-x[i])
            assert all((i in queries[x, m]) == (i in queries[z, m]) for m in masks)
            count = sum(i in queries[x, m] for m in masks)
            mark[x, i] = Q(2*count, len(masks))
            assert int(pivot[x, i]) <= mark[x, i] <= 1
            assert (1-mark[x, i])*delta[x, i] >= 0

    g = [Q(sum(output(x) for x in words if sum(x) == j), comb(n, j))
         for j in range(n+1)]
    diff = [b-a for a, b in zip(g, g[1:])]
    assert min(diff) < 0 < max(diff)
    tests = changes = 0
    for p in (Q(1, 9), Q(1, 2), Q(7, 8)):
        # Collect both pairings by lower edge weight before testing selectors.
        deriv = [Q(0)]*n
        marked = [Q(0)]*n
        paired = [Q(0)]*n
        common = [Q(0)]*(n+1)
        second = cost = charges = Q(0)
        for x in words:
            w = sum(x)
            mass = p**w * (1-p)**(n-w)
            for i in coords:
                j = w-x[i]
                deriv[j] += mass*delta[x, i]
                marked[j] += mass*mark[x, i]*delta[x, i]
            for m in masks:
                path = queries[x, m]
                prob = mass / len(masks)
                z = sum(x[i]-p for i in path)
                second += prob*z*z
                cost += prob*len(path)
                common[w] += prob*output(x)*z
                for i in path:
                    paired[w-x[i]] += prob*output(x)*(x[i]-p)
                # Per-leaf upper bound from the exact variation of binomial masses.
                a = sum(m)-len(path)
                charges += prob * sum(x[i] for i in path) * (1-p) * tv(binom(a, p))
        assert second == p*(1-p)*cost
        for k, prob_k in enumerate(binom(n-1, p)):
            assert deriv[k] == n*prob_k*diff[k]
            assert deriv[k] >= marked[k]
            assert p*(1-p)*marked[k]/2 == paired[k]
        for f in product((-1, 1), repeat=n+1):
            lhs = sum(t*a for t, a in zip(f, paired))
            rhs = sum(t*a for t, a in zip(f, common))
            assert abs(lhs-rhs) <= charges
            assert rhs**2 <= second
            changes += lhs != rhs
            tests += 1
    assert changes
    print("paths", len(queries), "selectors", tests, "nonzero shifts", changes,
          "slice means", *g)


def binom(a, p):
    return [comb(a, k)*p**k*(1-p)**(a-k) for k in range(a+1)]


def tv(seq):
    return sum(abs(x-y) for x, y in zip([0]+seq, seq+[0]))


def check_leaves():
    # Extremal monotone [0,1] responses are upper-tail indicators.
    cnt = 0
    for a in range(65):
        for p in (Q(1, 9), Q(1, 4), Q(1, 2), Q(7, 8)):
            b = binom(a, p)
            t = tv(b)
            assert (a+1)*p*(1-p)*t*t <= 1
            for k, (x, y, z) in enumerate(zip([0]+b, b+[0], binom(a+1, p))):
                assert (y-x)*(a+1)*p*(1-p) == ((a+1)*p-k)*z
            for r in range(a+2):
                assert tv([0]*r + b[r:]) <= t
                cnt += 1
    # Arbitrary responses on the unread bits violate the contraction.
    b = binom(32, Q(1, 2))
    bad = tv([mass*(k % 2) for k, mass in enumerate(b)])
    assert bad == 1 > tv(b)
    print("threshold leaves", cnt, "parity variation", bad, "base", tv(b))


if __name__ == "__main__":
    check_masks()
    check_leaves()
