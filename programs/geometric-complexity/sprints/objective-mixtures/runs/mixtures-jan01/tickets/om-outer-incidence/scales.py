"""Exact scale checks for the direct fixed-symmetry-class family."""
from fractions import Fraction as Q
from itertools import combinations, product


def verify(s, t, shift):
    k = sum(s)
    assert sum(t) * 3 == k
    ids = sum(([a]*x for a, x in enumerate(s)), [])
    ids = ids[shift:] + ids[:shift]
    # Conditional pair array, slightly mixed toward uniform.
    w = {}
    pairs = list(combinations(range(k), 2))
    eps = Q(1, 2**100)
    for i, j in pairs:
        a, b = ids[i], ids[j]
        p = Q(t[a]*(t[b]-(a == b)), s[a]*(s[b]-(a == b)))
        w[i,j] = w[j,i] = eps*p + (1-eps) * Q(k//3-1, 3*(k-1))
    dist, obs = {}, {}
    xi = Q(1, 9)
    for i in range(k):
        dist[i,i], obs[i,i] = 0, 0
    for i, j in pairs:
        d = max(abs(w[i,l]-w[j,l]) for l in range(k) if l not in (i,j))
        dist[i,j] = dist[j,i] = d
        # Unequal values even on a fixed pair of classes, subject only to (2).
        obs[i,j] = obs[j,i] = ((i+5*j) % 9+1)*xi*d
    for a, b, c in product(range(k), repeat=3):
        assert dist[a,b] <= dist[a,c]+dist[b,c]
    true = [min(l for l in range(k) if not dist[i,l]) for i in range(k)]
    reps = sorted(set(true))
    first = [min(obs[i,j] for i in range(j)) for j in range(1, k)]
    assert sum(u > 0 for u in first) == len(reps)-1
    if len(reps) == 1:
        return 0

    def read(b):
        a = {(i,j): b-min(b, x) for (i,j), x in obs.items()}
        z = [max(0, b-sum(a[l,j] for l in range(j))) for j in range(k)]
        c = [sum(z[:j+1]) for j in range(k)]
        for i in range(k):
            x = max(min(len(s)*a[i,j], len(s)*z[j], c[j]) for j in range(k))
            assert x == b*(reps.index(true[i])+1)

    read(xi*min(u for u in first if u))
    r = max(obs.values())
    for level in range(1, len(reps)):
        p = max(min(x, max(0, xi*r/2-x)) for x in obs.values())
        if not p:
            read(xi*r/2)
            return level
        r = p
    raise AssertionError("Too many positive distance levels")


if __name__ == "__main__":
    checks = []
    for t in [(1, 1, 1, 1), (0, 0, 1, 3), (0, 1, 1, 2), (2, 0, 1, 1)]:
        for s in [(3, 3, 3, 3), (2, 1, 3, 6), (2, 2, 2, 6)]:
            for shift in range(sum(s)):
                checks.append(verify(s, t, shift))
    print(len(checks), "rows and orders. Deepest level", max(checks))
