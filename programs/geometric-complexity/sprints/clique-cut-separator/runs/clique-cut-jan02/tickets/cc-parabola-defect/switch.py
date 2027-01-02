"""Compare the local losing deficit with two different interpolation drops."""
from fractions import Fraction as Q
from itertools import combinations, product

triples = list(combinations(range(6), 3))
words = [None, *product((0, 1), repeat=6)]
verts = list(product((1, 2), (1, -1)))
a = Q(2, 5)


def law(t):
    # A path in the strictly positive simplex. Half the law is uniform.
    u, v = (1-2*t)/2, Q(1, 4)
    p = {e: Q(1, 40) for e in triples}
    for i, j, k in product(range(2), repeat=3):
        p[i, j+2, k+4] += (1+(-1)**i*u)*(1+(-1)**j*v)/16
    assert sum(p.values()) == 1 and min(p.values()) > 0
    return p


def prices(p):
    W = {(i, j): sum(p[t] for t in triples if i in t and j in t)
         for i, j in combinations(range(6), 2)}
    s = [sum(w for e, w in W.items() if i in e)/2 for i in range(6)]
    return s[0]-s[1], s[2]-s[3], W


def probe(t, T):
    p = law(t)
    u, v, W = prices(p)
    assert u == (1-2*t)/4 and v == Q(1, 8)
    scores = {(j, sign): (3-j+T)*sign*u + (j-1)*v for j, sign in verts}
    h = max(scores.values())
    c = (max(0, v-abs(u)), max(0, abs(u)-v), abs(u)-u, abs(u)+u)
    assert h == (2+T)*abs(u)+c[0]
    table = {}
    for (j, sign), score in scores.items():
        f = (int(j == 1), int(j == 2), (3-j+T)*int(sign == 1), (3-j+T)*int(sign == -1))
        deficit = sum(v*w for v, w in zip(c, f))
        assert deficit == h-score
        for x in words:
            loss = 0 if x is None else sum(p[e] for e in triples if len({x[i] for i in e}) == 1)
            read = 0 if x is None else 1-sum(w for (i, j), w in W.items() if x[i] != x[j])/2
            assert loss == read
            table[j, sign, x] = loss+deficit
    return p, h, c, table


def check(T):
    Y, h, c, table = probe(Q(1, 3), T)
    d = table[1, 1, None]
    assert d == c[0] == Q(1, 24) and c[2] == 0
    assert table[2, 1, None] == 0
    drops = []
    for i, t in ((0, Q(5, 6)), (2, Q(23, 48))):
        s = (Q(1, 3)-a*t)/(1-a)
        A, hA, cA, TA = probe(s, T)
        B, hB, cB, TB = probe(t, T)
        assert all((1-a)*A[e]+a*B[e] == Y[e] for e in triples)
        assert TA[1, 1, None] == 0
        assert TB[(1, -1, None) if i == 0 else (2, 1, None)] == 0
        assert cA[i] == cB[i] == 0
        delta = (1-a)*hA+a*hB-h
        assert delta > 0
        for col in table:
            assert (1-a)*TA[col]+a*TB[col]-table[col] == delta
        drops.append(delta)
    assert drops[0] >= (1+T)*d and drops[0] == Q(27+16*T, 120)
    return d, drops


if __name__ == "__main__":
    for T in [0, 100, 10**60]:
        print("scale, deficit, drops", T, *check(T))
    print("column interpolation checks", 3*2*len(verts)*len(words))
