"""Exact tests in bits, with arbitrary additive shifts of likelihood ratios."""
from fractions import Fraction as F
from itertools import combinations, product

letters = range(8)
pairs = list(combinations(letters, 2))
r = 3
states = list(product(letters, repeat=r))
D, d = 8, 8
M = 8 * (D + 1)
B = 48 * (D + M)**2 // d


def parity(t):
    return (-1)**t.bit_count()


def put(x, i, t):
    return x[:i]+(t,)+x[i+1:]


def sign(x):
    return (x > 0) - (x < 0)


def psi(t):
    return F(B*t, B+abs(t))


def prime(t):
    return F(B, B+abs(t))**2


def direction(g, a):
    return sign(g)*min(1, F(max(abs(g)-D, 0), a))


def potential(x):
    a,b,c = x
    return parity(a)*parity(b)*parity(c) + (a&1)*(b&1) - (b&1)*(c&1)


def visible(x):
    a,b,c = x
    # Competing log weights +q and -q including ties and a large hub.
    return 10**6 * ((a&1)-(b&1))*((c&1)+1) + 2*((a>>1&1)-(c>>1&1))


def check():
    win = {sign(visible(x)) for x in states}
    assert win == {-1,0,1}
    hits, skips, small, large, absorbed = [0]*5
    for i in range(r):
        js = [j for j in range(r) if j != i]
        exterior = [x for x in states if x[i] == 0]
        rows = {x:[visible(put(x,i,t)) for t in letters] for x in exterior}

        def osc(j, u, v):
            vals = [rows[put((0,0,0),j,t)] for t in letters]
            tab = [y[u]-y[v] for y in vals]
            return max(tab)-min(tab)

        coeff = {(j,u,v):osc(j,u,v) for j in js for u,v in pairs}
        # H=1. The chosen proposal has at most one significant neighbour
        # on the first two rows. The third allows two, at equal strength.
        a = max(M, max(coeff.values()))
        H = max(sum(min(1,F(coeff[j,u,v],a))**2 for j in js)
                for u,v in pairs)
        assert 1 <= H <= 2
        for x in exterior:
            for u,v in pairs:
                g = rows[x][u]-rows[x][v]
                total = 0
                for j in js:
                    vals = [rows[put(x,j,t)] for t in letters]
                    gs = [y[u]-y[v] for y in vals]
                    c = coeff[j,u,v]
                    assert max(gs)-min(gs) == c
                    b = min(F(c,a),1)
                    h = [direction(t,a) for t in gs]
                    assert max(h)-min(h) <= 2*b
                    def clip(t):
                        return min(2*a,max(-2*a,t))
                    total += b*(clip(max(gs))-clip(min(gs)))
                    assert abs(g)>a or clip(max(gs))-clip(min(gs)) >= a*b
                assert total >= 0
            p = [potential(put(x,i,t)) for t in letters]
            assert max(p)-min(p) <= D
            delta = sum(parity(t)*p[t] for t in letters)
            assert abs(delta) >= d
            unary = [10**6*t for t in letters]
            for q, scale in ((rows[x],a), ([-v for v in rows[x]],a),
                             ([v//10**6 for v in rows[x]],M), (unary,M)):

                G = max(q)-min(q)
                for shift in (0,B,-2*B,10**7):
                    f = [p[t]-q[t]+shift for t in letters]
                    z = list(map(psi,f))
                    h = [direction(q[u]-q[v],scale)*(z[v]-z[u])
                         for u,v in pairs]
                    assert min(h)>=0
                    alt = sign(delta)*sum(parity(t)*z[t] for t in letters)
                    if G>=scale:
                        large += 1
                        assert sum(h)*4 >= max(z)-min(z)
                        absorbed += alt < 0
                    elif scale == M:
                        small += 1
                        assert alt >= F(d,2)*max(map(prime,f))
                    test = 20*sum(h)+(alt if scale==M else 0)
                    assert test>=0
                    if G>=scale or scale==M:
                        hits += 1
                        assert test >= min(F(d,2),1)*max(map(prime,f))
                    else:
                        skips += 1
    assert min(hits, skips, small, large, absorbed)>0
    print("active, skipped, Taylor, directional, negative alternation:",
          hits, skips, small, large, absorbed)


if __name__ == '__main__':
    check()
