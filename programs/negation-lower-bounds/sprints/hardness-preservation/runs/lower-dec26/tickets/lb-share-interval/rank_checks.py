"""Check the discrete identities behind (31) and the two rate comparisons."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def counts(w):
    q = comb(w, 2)
    a, b = q // 2, q - q // 2
    r = 6
    n = r + q
    total, tree, pivotal = ([0] * (n+1) for _ in range(3))
    via_fractions = [Q(0)] * (n+1)
    layers = [[y for y in range(1 << r) if y.bit_count() == h]
              for h in range(r+1)]
    # The two tree votes use disjoint triples. The graph vote only uses
    # the two specified counts. All three votes are increasing on zeros.
    def vote(y, i, l):
        left = (y & 7).bit_count() >= 2
        right = (y >> 3).bit_count() >= 2
        graph = max(i, l) >= (w + 1) // 2
        return left + right + graph >= 2

    def pi(h, i, l):
        return Q(comb(r, h) * comb(a, i) * comb(b, l), comb(n, h+i+l))

    fraction = {}
    for h, i, l in product(range(r+1), range(a+1), range(b+1)):
        v = h + i + l
        mass = comb(a, i) * comb(b, l)
        accepted = [y for y in layers[h] if vote(y, i, l)]
        total[v] += len(accepted) * mass
        tree[v] += len(accepted) * mass * h
        pivotal[v] += mass * sum(not vote(y ^ (1 << bit), i, l)
                                 for y in accepted for bit in range(r) if y >> bit & 1)
        fraction[h, i, l] = Q(len(accepted), len(layers[h]))

    steps = 0
    for (h, i, l), a0 in fraction.items():
        if not h:
            continue
        e = a0 - fraction[h-1, i, l]
        assert e >= 0
        via_fractions[h+i+l] += pi(h, i, l) * h * e
        for cap, m, j, k in ((a, i, i+1, l), (b, l, i, l+1)):
            if m < cap:
                assert fraction[h-1, j, k] >= a0 - e
                ratio = Q((cap-m)*h, (m+1)*(r-h+1))
                assert pi(h-1, j, k) == pi(h, i, l)*ratio
                steps += 1

    for v in range(1, n+1):
        assert pivotal[v] == tree[v] - (r*total[v-1] - tree[v-1])
        assert pivotal[v] == via_fractions[v] * comb(n, v)
    return n, steps


def profiles():
    b = Q(53, 100)
    checks = 0
    for g in [Q(1)] + [Q(i, 100) for i in range(150, 201)]:
        bound = g / (1+g)
        c1 = 2*g / (g+2)
        c2 = g / (2*g+1)
        assert c1 > bound > c2
        switch = c1*b / (c1-c2)
        assert switch == (4*b/3)*(1+1/(2*g))
        assert (switch < 1) == (g > 1)
        for u in [Q(i, 8) for i in range(1, 17)]:
            # The equal-half max rule has projection y = u/(1+g).
            y = u/(1+g)
            z = u-y
            assert g*y*y + z*z == bound*u*u
            assert g*y == z
            # Direct one-count comparison using u = (1 + 1/g)*a.
            a = g*u/(1+g)
            assert bound*u*u/2 - g*(u-a)**2/2 == a*a/2
            checks += 1
    return checks


if __name__ == "__main__":
    checks = [counts(w) for w in range(4, 12)]
    print("ranks, exchanges", *map(sum, zip(*checks, strict=True)))
    print("rate identities", profiles())
