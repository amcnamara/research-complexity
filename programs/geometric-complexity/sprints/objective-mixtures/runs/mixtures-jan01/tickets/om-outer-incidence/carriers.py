"""Small exact geometric checks for carriers, polar and patches."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

checks = Counter()


def words():
    # At r=2 the pair prices are the coordinate vectors.
    for s, t, *bits in product(range(2), repeat=8):
        losses = []
        for i, j in combinations(range(6), 2):
            hits = bits[i] + bits[j]
            losses.append(t*(1-s)+(s-t)*hits+hits*(hits-1)//2)
        assert min(losses) >= 0 and max(losses) <= 3
        yield tuple(losses)


def boxes():
    # Outer [-1,0]^15. First coordinate the mean of two interval variables.
    # The lift has one additional invisible nonnegative ray.
    # For each of the first four interval variables a bit is available for
    # the positive lower slack and another for the positive upper slack.
    # All other intervals have both bits available.
    # The inner body is [-1/2,0]^15.
    delta, gamma = F(1, 8), F(1, 8)
    intervals = {1: (0, 0), 2: (-1, -1), 3: (-1, 0)}
    trial = tuple(words())
    # Slice intervals for (1-delta)P + delta(Q-gamma*b).
    slices = {v: (-1+delta/2-delta*gamma*v, -delta*gamma*v) for v in range(4)}
    for lo, hi in slices.values():
        assert -1 < lo < F(-1, 2) < hi <= 0
    for *states, ray in product(range(4), range(4), range(4), range(4), range(2)):
        checks['bit_sets'] += 1
        if 0 in states:
            # Both affine slacks must vanish, but their sum is one.
            checks['infeasible'] += 1
            continue
        ab = [intervals[i] for i in states]
        first = tuple(F(x+y, 2) for x, y in zip(*ab[:2]))
        projection = [first]+ab[2:]+[(-1, 0)]*12
        carrier = [(l, h) if l == h and l in (-1, 0) else (-1, 0)
                   for l, h in projection]
        if projection != carrier:
            checks['partial_images'] += 1
        # Midpoint in the projected face, often neither a cube vertex nor
        # the center of the carrier. The free ray can be fixed at zero.
        z = tuple(F(l+h, 2) for l, h in projection)
        assert all(l == h == x or l < x < h for x, (l, h) in zip(z, carrier))
        for val, (lo, hi) in zip(states, ab):
            mid = F(lo+hi, 2)
            assert (int(mid+1 > 0)+2*int(-mid > 0)) == val
            assert all(x == 0 or F(1, 2) <= x <= 1 for x in (mid+1, -mid))
        assert ray in (0, 1)
        positive = all(h != -1 for l, h in carrier)
        for b in trial:
            accept = positive and all(q == 0 or l < 0 for (l, h), q in zip(carrier, b))
            feasible = all(max(l, slices[q][0]) <= min(h, slices[q][1])
                           for (l, h), q in zip(projection, b))
            common_point = all(slices[q][0] <= x <= slices[q][1] for x, q in zip(z, b))
            assert accept == feasible == common_point
            checks['slice_tests'] += 1
            checks['passes'] += int(accept)


def polar():
    # Recenter and rescale the same outer and inner to [-1,1]^15 and [0,1]^15.
    # On a polar face the inner support is the total positive weight.
    # Check all face signs on six axes, including relative interior, and
    # the reverse crop at a relative-interior point of the primal face.
    delta = F(1, 8)
    for signs in product((-1, 0, 1), repeat=6):
        size = sum(map(abs, signs))
        if size == 0:
            continue
        inner_touch = all(s >= 0 for s in signs)
        polar_min = min(int(s > 0) for s in signs if s)
        polar_mean = F(sum(int(s > 0) for s in signs), size)
        assert (polar_min <= 1-delta) == (polar_mean <= 1-delta) == (not inner_touch)
        # At the primal representative (unfixed coordinates zero), the
        # maximum on the crop is 1 for any negative sign, 1-delta otherwise.
        crop_support = max(1 if s < 0 else (1-delta)*s for s in signs)
        assert (crop_support <= 1-delta) == inner_touch
        checks['polar_faces'] += 1


def private():
    r, k = 5, 15
    edges = tuple(combinations(range(k), 2))
    mu = (F(comb(r, 2), len(edges)),)*len(edges)

    def price(labels):
        return tuple(F(int(i in labels and j in labels)) for i, j in edges)

    def singleton(w, i):
        return sum(x for x, e in zip(w, edges) if i in e)/(r-1)

    def disagreement(w, i, j):
        return singleton(w, i)+singleton(w, j)-2*w[edges.index((i, j))]

    for length in range(1, r+1):
        tail = set(range(length, length+r-1))
        anchors = [price(tail | {i}) for i in range(length)]
        B, C = [price(tail | {e}) for e in (k-2, k-1)]
        T = price((tail-{length+2}) | {k-2, k-1})
        eps = F(1, 2**64)
        nu = tuple((1-eps)*x+eps*y for x, y in zip(mu, T))

        def coeff(w, i):
            return singleton(w, i)-F(k-1, r-1)*w[edges.index((i, k-1))]

        def projection(w):
            values = [coeff(w, i) for i in range(length)]
            return tuple(x-sum(a[j]*c for a, c in zip(anchors, values))
                         for j, x in enumerate(w))

        for i, a in enumerate(anchors):
            assert all(coeff(a, j) == int(i == j) for j in range(length))
            assert not any(projection(a))
            checks['private_masks'] += 1
        for w in (mu, nu, B, C):
            assert projection(w) == w
        for w in (B, C, tuple((b+c)/2 for b, c in zip(B, C))):
            combined = tuple(x+sum((i+1)*a[j] for i, a in enumerate(anchors))
                             for j, x in enumerate(w))
            assert projection(combined) == w
            u = length
            assert disagreement(w, u, u+1) == disagreement(w, u, u+2) == 0
            assert disagreement(mu, u, u+1) == disagreement(mu, u, u+2) > 0
            assert disagreement(nu, u, u+2)-disagreement(nu, u, u+1) == eps
            assert all(disagreement(w, i, j) >= 0 for i, j in edges)
            checks['projected_prices'] += 1
        assert any(b != c for b, c in zip(B, C))
        assert any((b-F(1, 2))*(c-F(1, 2)) < 0 for b, c in zip(B, C))


if __name__ == '__main__':
    boxes()
    polar()
    private()
    print(dict(checks))
