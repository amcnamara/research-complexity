"""Exact finite identities for the list lifting argument on three bits."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

from components import alphabet, center, labels, slack, subsets

k = 3
q = alphabet(k)
words = subsets(range(k))
indices = {x: [i for i, term in enumerate(labels(k)) if set(term) <= x] for x in words}


def transformed(w):
    a = w[0]
    y = w[1:]
    E = sum(min(abs(v), abs(v-s*a)) for v, s in zip(y, q, strict=True))
    beta = max(a-4*E, 0)
    t = [(4 if s == 1 else -2)*v-2*a for v, s in zip(y, q, strict=True)]
    c = [max(b, 0)-max(b-max(a, 0), 0) for b in t]
    d = [s*p-v for s, p, v in zip(q, c, y, strict=True)]
    L = sum(max(-u, 0) for u in d)
    eta = min(2*beta, max(a-L, 0))
    xi = [min(eta, max(u-L, 0)) for u in d]
    residual = [v-s*min(p, eta)+r for v, s, p, r in zip(y, q, c, xi, strict=True)]
    return E, beta, d, L, eta, xi, (a-eta, *residual)


def perturbations():
    count = Counter()
    for z in product(*[(0, s) for s in q]):
        # Independent codes, including inconsistent bit and pair choices.
        for change in product((-1, 0, 3), repeat=len(q)):
            for a in (32, 256):
                w = (a, *(a*s-u for s, u in zip(z, change, strict=True)))
                E, beta, d, L, eta, xi, phi = transformed(w)
                assert min(eta, *xi) >= 0
                if not beta:
                    assert phi == w and eta == 0 and not any(xi)
                    count["inactive"] += 1
                    continue
                assert tuple(d) == change and 0 < eta <= a-L
                if all(u > 0 for u in d) and 8*E < a:
                    assert eta == a and xi == d and not any(phi)
                    count["collapsed"] += 1
                if 2*beta < a-L:
                    count["transition"] += 1
                for x, J in indices.items():
                    m = 1-sum(z[i] for i in J)
                    h = a-sum(w[i+1] for i in J)
                    y = phi[0]-sum(phi[i+1] for i in J)
                    assert h == y + m*eta + sum(xi[i] for i in J)
                    count["identities"] += 1
                    if h >= 0:
                        assert m >= 0 and y >= 0
                        if m == 0 and L > 0 and any(xi[i] for i in J):
                            count["zero rows with negative terms and removal"] += 1
                        if h == 0 and m == 0:
                            assert y == 0 and all(xi[i] == 0 for i in J)
                            count["exact zero"] += 1
                    if m < 0:
                        assert h < 0
                        count["invalid rows excluded"] += 1
    assert all(count[key] for key in ("transition", "invalid rows excluded", "collapsed",
                                      "zero rows with negative terms and removal"))
    print(dict(count))


def memberships(A):
    disjoint = frozenset(x for x in words if not (x & A))
    big = frozenset(x for x in words if len(x & A) >= 2)
    both = disjoint | big
    return (disjoint, big, frozenset(x for x in both if 0 in x),
            frozenset(x for x in both if 1 in x))


def split_lists():
    observed = [set() for _ in range(4)]
    count = Counter()
    for A in words:
        z = center(k, A)
        chosen = memberships(A)
        seen = [set() for _ in chosen]
        for x in words:
            m = slack(z, k, x)
            total = sum(j for j, item in enumerate(chosen, 1) if x in item)
            assert (m > 0) == (total > 0)
            weights = [Q(m, total) if x in item else Q(0) for item in chosen]
            assert sum(j*c for j, c in enumerate(weights, 1)) == m
            for j, c in enumerate(weights):
                if c:
                    seen[j].add(x)
            count["overlaps"] += sum(c > 0 for c in weights) > 1
            # Independent small inward displacements of every coordinate.
            for d in (range(1, 7), range(6, 0, -1)):
                w = (256, *(256*y-r for y, r in zip(z[1:], d, strict=True)))
                E, _, _, _, eta, xi, phi = transformed(w)
                assert 8*E < 256 and not any(phi)
                assert slack(w, k, x) == (sum(j*c*eta for j, c in enumerate(weights, 1))
                                          + sum(xi[i] for i in indices[x]))
                count["selected identities"] += 1
        for j, S in enumerate(seen):
            assert S == chosen[j]
            observed[j].add(frozenset(S))
    assert count["overlaps"] > 0
    print("Distinct sets per designated label", [len(s) for s in observed], dict(count))


if __name__ == "__main__":
    perturbations()
    split_lists()
