"""Exact polynomial coefficients and layout-independent support checks."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb
from checks import block_pairs, loss, moments, power_set
from switches import masks


def check_identity(h, z, b):
    # Use the signed monomial coefficients of the interpolation squares.
    t = 2*b
    support = frozenset(i for i, x in enumerate(h) if x > 0)
    assert all(Q(1, b) <= h[i] <= 1 for i in support)
    assert all(0 <= x <= 1 for x in z.values())
    sets = list(power_set(support))
    F = {s: loss(h, z, s) for s in sets}
    assert all(F[s] >= 0 for s in sets if len(s) <= t)
    delta = [0]*(t+1)
    for a in range(t+1):
        delta[a] = [sum((-1)**(j-f)*comb(j, f)*sum(
            (-1)**u*comb(f, u) for u in range(min(f, t-a)+1))**2
            for f in range(j+1)) for j in range(2*(t-a)+1)]
    # delta[a][j] is the coefficient of x_(S union W), |S|=a, |W|=j.
    # It is the subset inversion of the square of a truncated product.
    scale = t*t * (1+t*t) * 4**(2*t)
    extra = {}
    terms = 0
    for s in sets:
        j = len(s)
        if j <= t:
            continue
        H = sum(h[i] for i in s)
        Z = sum(z[i, j] for i, j in combinations(sorted(s), 2))
        assert t*t*F[s] >= 1 and 2*Z >= H
        coeff = 0
        if t < j <= 2*t:
            coeff += F[s]
        if t < j-1 <= 2*t:
            coeff += 2*Z-H
        if t < j-2 <= 2*t:
            coeff += Z
        val = sum(F[a]*delta[len(a)][j-len(a)]
                  for a in power_set(s) if len(a) <= t and j+len(a) <= 2*t)
        extra[s] = scale*coeff-val
        assert extra[s] >= 0
        terms += 1
    for x in sets:
        j = len(x)
        denominator = 1 + scale*sum(comb(j, a) for a in range(t+1, 2*t+1))
        ve = Q(0)
        for s in power_set(x):
            a = len(s)
            if a <= t:
                v = sum((-1)**u*comb(j-a, u) for u in range(t-a+1))
                ve += F[s]*v*v
            else:
                ve += extra[s]
        assert denominator*F[x] == ve
    return len(sets), terms


def block_case(t):
    a, b, c = block_pairs(t)
    h = [t/5]*5 + [(5-t)/10]*10
    z = {(i, j): a if j < 5 else b if i < 5 else c
         for i, j in combinations(range(15), 2)}
    return h, z


def row_supports(z):
    labels = sorted(set().union(*z))
    return {frozenset({i} | {j for j in labels if i != j and z[min(i, j), max(i, j)]})
            for i in labels}


def switch_supports():
    q, b = 4, 3
    edges = list(combinations(range(q), 2))
    core = frozenset(range(36, 41))
    k = 42
    raw = [a | core for a in masks(q, b, edges, (0, 1, 1, 0, 0, 1))]
    _, z = moments({a: Q(1, len(raw)) for a in raw}, k)
    # Scramble labels and add an unknown uniform amount.
    shuffle = lambda i: (11*i+1) % k
    obs = {tuple(sorted((shuffle(i), shuffle(j)))): 17+c for (i, j), c in z.items()}
    uniform = min(obs.values())
    active = row_supports({e: y-uniform for e, y in obs.items()})
    for v in range(q):
        group = raw[v*4:v*4+4]
        u, _ = moments({a: Q(1, len(group)) for a in group}, k)
        assert min(p for p in u if p) == Q(1, 2)
        assert frozenset(shuffle(i) for i, p in enumerate(u) if p) in active
    assert uniform == 17
    return q


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    # Three independent binary choices. The empty set of extra labels is harmless.
    for pairs in (3, 4, 5):
        from itertools import product
        mu = {frozenset(2*i+b for i, b in enumerate(w)): Q(1, 2**pairs)
              for w in product((0, 1), repeat=pairs)}
        print("Cube readings and high coefficients", check_identity(*moments(mu, 2*pairs), 2))
    print("Recovered component supports after relabeling", switch_supports())
    for t in (Q(2), Q(5, 2), Q(3, 2)):
        h, z = block_case(t)
        assert min(loss(h, z, s) for s in power_set(range(15)) if len(s) <= 8) == {
            Q(2): 0, Q(5, 2): Q(1, 16), Q(3, 2): Q(-1, 8)}[t]
    print("Small-set signs on tie, free input and forbidden array passed")
