"""Exact GROUP localization on all displayed words of the r=1 model."""

from fractions import Fraction as F
from itertools import product


def points(d):
    return [(F(i, d), F(j, d), F(d-i-j, d))
            for i in range(d+1) for j in range(d+1-i)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def losses():
    for s, t, *bits in product(range(2), repeat=5):
        yield tuple(t-s*t+(s-t)*v for v in bits)


def deficits(w):
    # Negative triangle with vertices 0, e_tv1-e_tv2, (e_tv1-e_tv2)/2-e_tv3.
    u = w[0]-w[1]
    values = (0, u, u/2-w[2])
    return tuple(max(values)-x for x in values)


def column(g, v):
    # Full cell v in {0,1} uses its favored endpoint, the tie, and mask 3.
    f = (g[1-v], (g[0]+g[1])*F(1, 2), g[2])
    return (*f, 3-sum(f))


def coefficients(w, v, shift):
    c = (w[1-v]-w[v], 2*w[v], w[2])
    assert shift >= 3*deficits(w)[v]
    return tuple(z+shift/3 for z in (*c, 0))


def check():
    words = list(losses())
    assert len(words) == 32
    for i in range(3):
        assert tuple(int(i == j) for j in range(3)) in words
    tie = (F(1, 2), F(1, 2), F(0))
    assert deficits(tie) == (0, 0, 0)
    count = checks = 0
    anchors = points(3)+[(F(1, 10**30), F(1)-F(1, 10**30), F(0))]
    for w in points(8)+[(F(1, 2)-F(1, 10**40), F(1, 2)+F(1, 10**40), F(0))]:
        t = deficits(w)
        assert (t[2] == 0) == (w == tie)
        for p in anchors:
            v = max(range(3), key=p.__getitem__)
            if v == 2:
                v = 0  # T_0 <= 2 T_2 on the entire simplex.
            assert deficits(w)[v] <= 6*dot(t, p)
            for eta, anchor_word in ((F(1, 7), words[0]), (F(1, 10**20), words[9])):
                gamma = 18/eta
                e = dot(w, anchor_word)+gamma*dot(t, p)
                c = coefficients(w, v, eta*e)
                assert min(c) >= 0
                for g in words:
                    f = column(g, v)
                    assert min(f) >= 0
                    charged = dot(c, f)
                    assert charged == dot(w, g)+eta*e
                    count += 1
                    for q in range(3):
                        # A single copy of the negative triangle slacks.
                        assert charged + gamma*t[q] == dot(w, g)+gamma*t[q]+eta*e
                        checks += 1
    return count, checks


if __name__ == "__main__":
    print("anchored slices and all translated cells", *check())
