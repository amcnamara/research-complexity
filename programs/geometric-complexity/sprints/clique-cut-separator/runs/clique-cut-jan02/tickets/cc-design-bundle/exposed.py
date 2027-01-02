"""A genuine rank-one crossing profile with many distinct strict sections."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random
from sections import binary, encoding, run


def profile(s, t):
    assert 4 <= t <= s//2 and s % (2*t) == 0
    k = 3*s
    G, H = list(range(s)), list(range(s, 2*s))
    marker, fill = 2*s, list(range(2*s+1, k))
    cells = [G, H, fill, [marker]]
    w = [1+Q(2**i, 2**(10*s)) for i in G]
    B = 4*s*s
    W, P = sum(w), sum(x*x for x in w)
    K = Q(s-3, 2*((s-1)*(t-1)-s+2))
    z = {(i, j): w[i]*w[j]+K*(w[i]**2+w[j]**2) for i, j in combinations(G, 2)}
    h = {}
    classes = [Q(0)]*3
    for i in G:
        row = sum(z[min(i, j), max(i, j)] for j in G if i != j)
        assert row == W*w[i]+(K*(s-2)-1)*w[i]**2+K*P
        solo = (B*w[i]-(s-2)*row)/(s-1)
        assert solo > 0
        h[i] = solo+row
        classes[1] += solo
        classes[2] += row/2
    p = {s+i: (2-w[i])/B for i in G}
    p[marker] = ((W+B)/(s-1)-2*t)/B
    for j in fill:
        p[j] = (1-p[marker]-sum(p[i] for i in H))/(s-1)
    assert sum(p.values()) == 1 and min(p.values()) > 0
    for i in G:
        for j in p:
            z[i, j] = B*w[i]*p[j]

    # Exchangeable within fillers. Only pairs of outside labels remain.
    extra = Counter()

    def add(weight, selected, nf):
        assert 0 <= nf <= s-1
        for e in combinations(sorted(selected), 2):
            extra[e] += weight
        for x in selected:
            extra[x, -1] += weight*Q(nf, s-1)
        extra[-1, -1] += weight*Q(nf*(nf-1), (s-1)*(s-2))

    for u in (1, 2):
        count = s-u
        chance = count*p[marker]
        rates = {j: count*p[j] for j in H}
        rates[None] = 1-sum(rates.values())
        assert 0 < chance < 1 and all(v > 0 for v in rates.values())
        for x, rate in rates.items():
            for m, prob in [(0, 1-chance), (1, chance)]:
                A = ([] if x is None else [x])+([marker] if m else [])
                add(classes[u]*rate*prob, A, count-len(A))
    # Mass s^8 chooses the marker, d uniform H options and uniform fillers.
    d = s//(2*t)
    power = s**8
    for i in H:
        extra[i, marker] += power*Q(d, s)
        extra[i, -1] += power*Q(d, s)*Q(s-1-d, s-1)
    for e in combinations(H, 2):
        extra[e] += power*Q(d*(d-1), s*(s-1))
    extra[marker, -1] += power*Q(s-1-d, s-1)
    extra[-1, -1] += power*Q((s-1-d)*(s-2-d), (s-1)*(s-2))
    # Unit mass uniformly inside the 2s outsiders.
    for i, j in combinations(sorted(p), 2):
        ix, jx = (-1 if i in fill else i), (-1 if j in fill else j)
        z[i, j] = extra[ix, jx]+Q(s*(s-1), 2*s*(2*s-1))
    M = sum(classes)+power+1
    rows = Counter()
    for (i, j), v in z.items():
        rows[i] += v
        rows[j] += v
    assert sum(z.values()) == comb(s, 2)*M and min(z.values()) > 0
    assert all(rows[i] == (s-1)*h[i] for i in G)
    h = {i: rows[i]/(s-1) for i in rows}
    assert max(h.values()) < M
    order = sorted(h, key=h.get)
    assert set(order[:s]) == set(G) and set(order[s:2*s]) == set(H)
    assert set(order[2*s:-1]) == set(fill) and order[-1] == marker
    return cells, z, h, M, w, K


def verify(s, t):
    cells, z, h, M, w, K = profile(s, t)
    G, H, fillers, (marker,) = cells
    P = sum(x*x for x in w)
    rng = Random(3125)
    count = 0
    for step in range(s):
        T = {(step+i) % s for i in range(t)}
        U = {marker} | {s+i for i in T}
        assert Q(7, 5)*M < sum(h[i] for i in T | U) < Q(8, 5)*M
        a = {i: sum(z[i, j] for j in U)-h[i] for i in G}

        def reading(X):
            return sum(a[i] for i in X)+sum(z[e] for e in combinations(sorted(X), 2))

        for n in [0, 1, t-1, t, t+1, s-1, s]:
            X = set(rng.sample(G, n))
            if X == T:
                continue
            gap = reading(X)-reading(T)
            want = (sum(w[i] for i in X)-sum(w[i] for i in T))**2/2
            want += K*(n-t)*(sum(w[i]**2 for i in X)-P/(s-1))
            assert gap == want > 0
            count += 1
    fields = encoding(z)
    bound, stats = run(s, fields, forest=[binary(G), binary(H), binary(fillers), marker])
    assert bound*M >= Q(1, 7) and stats['positive'] > 0 and stats['interior'] > 0
    print('slots, selected, probes, final tests, positive charges, interior mixes',
          s, t, count, stats['final'], stats['positive'], stats['interior'])


if __name__ == '__main__':
    for shape in [(8, 4), (12, 6), (16, 4)]:
        verify(*shape)
