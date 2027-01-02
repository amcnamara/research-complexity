"""Canonical four-cycle copies and the affine correction on shorter subsets."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def cycle(q, bitwidth, shift, sign):
    # Two copies of a square. Left vertices 0,2 have readings s,0.
    # Right vertices 1,3 have readings t,0. The second copy adds four.
    assert sign in (-1, 1) and 0 <= q < 1 << bitwidth
    scale = 1 << shift
    cap = (1 << bitwidth)-1
    delta = {}
    for i, j, parity in ((0, 1, 1), (0, 3, -1), (2, 1, -1), (2, 3, 1)):
        positive = parity == sign
        raw = q if positive else cap ^ q
        assert raw == (q if positive else cap-q)
        for a, b in ((0, 4), (4, 0)):
            delta[i+a, j+a] = raw*scale
            if not positive:
                delta[i+a, j+b] = -cap*scale
    return delta


def verify_cycles():
    count = 0
    for b in range(1, 7):
        for h, sign in product(range(4), (-1, 1)):
            base = cycle(0, b, h, sign)
            for q in range(1 << b):
                diff = cycle(q, b, h, sign)
                for i in range(8):
                    assert sum(z for e, z in diff.items() if i in e) == 0
                for e, z in diff.items():
                    high = (e[0]+e[1]+1) << (b+h+2)
                    assert high+z > 0
                    if z >= 0:
                        assert high+z == high | z
                    else:
                        assert z == base[e]
                for s, t in product((0, 1), repeat=2):
                    word = (s, t, 0, 0)*2
                    assert sum(z*word[i]*word[j] for (i, j), z in diff.items()) == (
                        2*sign*(1 << h)*q*s*t)
                    count += 1
    print("Canonical square readings", count)


def verify_tilt():
    count = 0
    for R in (4, 5, 6):
        n, u = 3*R, R-1
        edges = list(combinations(range(n), 2))
        raw = cycle(5, 3, 1, -1)
        diff = {tuple(sorted(e)): Q(z, 1000000) for e, z in raw.items()}
        def inclusion(j):
            return Q(comb(u, j), comb(n, j))
        lam = inclusion(2)-2*inclusion(3)+inclusion(4)
        assert lam == inclusion(2)*Q((n-u)*(n-u-1), (n-2)*(n-3))
        tilt = Q(R-2, R)/lam
        singles, pairs, mass = [Q(0)]*n, dict.fromkeys(edges, Q(0)), Q(0)
        for subset in combinations(range(n), u):
            subedges = list(combinations(subset, 2))
            inc = tilt*sum(diff.get(e, 0) for e in subedges)
            assert abs(inc) < Q(1, 100)
            change = inc/comb(n, u)
            mass += change
            for i in subset:
                singles[i] += change
            for e in subedges:
                pairs[e] += change
            count += 1
        assert mass == 0 and not any(singles)
        assert all(pairs[e] == Q(R-2, R)*diff.get(e, 0) for e in edges)
    print("Shorter subsets", count)


if __name__ == "__main__":
    verify_cycles()
    verify_tilt()
