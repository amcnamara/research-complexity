"""Arithmetic and combinatorial checks for cap.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb

checks = Counter()


def parameters():
    for p in (1009, 2053, 4099, 8191, 65537):
        r, s = p*p, p//256
        f, c = 2*r-1, r**4
        u, v = Q(r-1, f), Q((r-1)*(r-2), f*(f-1))
        w, t = Q(r, f), Q(r*(r-1), f*(f-1))
        eps = Q(1, 100)
        assert (u+(v-eps)/2)**2 < 2*(1-eps)*(v-eps)
        assert c*eps-s*s*t >= c*eps/2
        assert c*v > s*s*t
        data = comb(r, 2)
        fillers = comb(f, 2)*(c*v-s*s*t)
        assert (data+fillers+f*c*u)/comb(r, 2) == c-s*s+1
        assert (s-1)*(s-2) < 2*s*s
        eta = Q(200*(s*s+2), c)
        assert eta < Q(1, 5)
        assert Q(1, 4)+2*eta+Q(13*s, p)+Q(4*(s*s+2), p*p) < Q(1, 3)
        assert 12*(s*s+2) <= 25*s*s
        for a in range(2):
            for j in (0, 1, s, r):
                for l in (0, 1, 2, f):
                    loss = (c*((1-a)*(1-u*l)+v*comb(l, 2))
                            - s*s*(1-w*l+t*comb(l, 2))+1-j+comb(j, 2))
                    direct = (c-s*s+1-c*a-j-(c*u-s*s*w)*l
                              + comb(j, 2)+c*u*a*l+(c*v-s*s*t)*comb(l, 2))
                    assert loss == direct
                    assert loss >= c*eps/2*(1-a+comb(l, 2))-s*s+1-j+comb(j, 2)
                    assert (a+l-Q(3, 2))**2 == Q(1, 4)+2*(1-a)*(1-l)+2*comb(l, 2)
                    checks["word formulas"] += 1
        checks["large parameter cases"] += 1


def lines():
    for p in (3, 5, 7, 11, 13):
        points, pairs = Counter(), Counter()
        for b in range(p):
            for c in range(p):
                line = [(i, (b*i+c) % p) for i in range(p)]
                points.update(line)
                pairs.update(combinations(line, 2))
                checks["lines"] += 1
        assert len(points) == p*p and set(points.values()) == {p}
        assert set(pairs.values()) == {1}
        checks["pair incidences"] += len(pairs)


if __name__ == "__main__":
    lines()
    parameters()
    print(dict(sorted(checks.items())))
