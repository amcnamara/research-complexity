"""Exact check of (1)-(8), including distinct preimages of the same sum.

Two selectors, two left labels, two right labels. Prices are doubled.
Use Q = C so that swapping the two words creates coincidences.
"""

from collections import Counter
from itertools import combinations, product

bits = list(product((0, 1), repeat=2))
words = list(product(bits, repeat=3))
labels = list(product(bits, repeat=2))
I = range(2)
pairs = list(product(I, repeat=2))
K, P, L = 6, 14, 128
axes = [(a,) for a in range(6)] + list(combinations(range(6), 2))


def point(word):
    b = sum(word, ())
    return tuple(b[h[0]] * b[h[-1]] for h in axes)


def combine(*terms):
    return tuple(sum(a * v[k] for a, v in terms) for k in range(len(axes)))


def unit(*indices):
    return tuple(int(axis == indices) for axis in axes)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def tight(B, i, eta):
    return ((1-i, i), B[i], eta)


def price(A, X):
    return combine((P, unit(0)), (P, unit(1)), (-2*P, unit(0, 1)),
                   *((X[a][j], unit(2+a, 4+j)) for a, j in pairs),
                   *((-(1-A[i][a])*sum(X[a]), unit(i, 2+a)) for i, a in pairs),
                   *((-sum(A[i][a]*X[a][j] for a in I), unit(i, 4+j))
                     for i, j in pairs))


def run():
    pts = {c: point(c) for c in words}
    c0 = pts[tight(labels[0], 0, bits[0])]
    # One old slack factor per word. Check that every integral sum has
    # a well-defined vector of word multiplicities, even under swapping.
    old = {}
    for c, d in product(words, repeat=2):
        s = combine((1, pts[c]), (1, pts[d]))
        assert old.setdefault(s, Counter([c, d])) == Counter([c, d])
    assert len(old) == len(words)*(len(words)+1)//2
    rows = []
    for A, X in product(labels, product(product((1, 3), repeat=2), repeat=2)):
        w = price(A, X)
        T = {c: P-dot(w, pts[c]) for c in words}
        assert min(T.values()) == 0
        for i, eta in product(I, bits):
            assert T[tight(A, i, eta)] == 0
        rows.append((A, X, w, T))
    arrays = {aj: set() for aj in pairs}
    chosen = {}
    collisions = zeros = cases = 0
    for B in labels:
        z = tight(B, 0, bits[0])
        h = {(i, a): (combine((-1, unit(i, 2+a))) if B[i][a] else
                      combine((1, unit(i, 2+a)), (1, unit(2+a, 4)), (1, unit(2+a, 5))))
             for i, a in pairs}
        hB = combine(*((-L, d) for d in h.values()))
        supports = set()
        D = {}
        for c in words:
            y, x, v = c
            u = sum(y)
            s = combine((1, pts[c]), (K-1, c0))
            selected = combine((1, s), (K, pts[z]), (1, hB))
            assert selected not in chosen
            chosen[selected] = B, c
            if z != c:
                # Use c' = z and z' = ((K-1)z+c)/K in the same pair.
                other = combine((1, pts[z]), (K-1, c0), (K-1, pts[z]), (1, pts[c]), (1, hB))
                assert selected == other
                collisions += 1
            weights = Counter()
            for i in I:
                total = 0
                for eta in bits:
                    # Three times the mass 3 Pr[eta].
                    a, b = (1 + y[i]*v[j] for j in I)
                    k = (a if eta[0] else 3-a)*(b if eta[1] else 3-b)
                    assert k > 0
                    total += k
                    d = tight(B, i, eta)
                    weights.update({word: k*m for word, m in
                                    old[combine((1, pts[d]), (1, pts[z]))].items()})
                assert total == 9
            supports.add(frozenset(weights))
            U3 = combine(*((wgt, pts[d]) for d, wgt in weights.items()), (-3*K, pts[z]))
            gamma = {(i, a): 2-y[i]*x[a] if B[i][a] else 1+y[i]*x[a] for i, a in pairs}
            d = D[c] = {(a, j): int(u == 0) - x[a]*v[j] +
                        sum(y[i]*(v[j] if B[i][a] else x[a]) for i in I) for a, j in pairs}
            assert min(d.values()) >= 0 and all(1 <= b <= 2 for b in gamma.values())
            G = combine(((u-1)**2, unit(0)),
                        *((d[a, j]-int(u == 0), unit(2+a, 4+j)) for a, j in pairs))
            kappa3 = combine((1, U3), (-3, s), (-3, G),
                             *((3*gamma[k], h[k]) for k in pairs))
            projected3 = combine((1, U3), (3*K, pts[z]), (-3, G), (-1, kappa3),
                                 *((3*(gamma[k]-L), h[k]) for k in pairs))
            assert projected3 == tuple(3*b for b in selected)
            for A, X, w, T in rows:
                assert dot(w, kappa3) == 0
                old3 = sum(k*T[r] for r, k in weights.items())
                base = P*(u-1)**2 + sum((d[a, j]-int(u == 0))*X[a][j] for a, j in pairs)
                residual = sum((L-gamma[i, a])*sum(X[a]) for i, a in pairs if A[i][a] != B[i][a])
                assert min(old3, base, residual) >= 0
                target = T[c] + K*T[z] - dot(w, hB)
                assert old3 + 3*(base+residual) == 3*target
                assert (target == 0) == (A == B and T[c] == 0)
                cases += 1
                zeros += int(target == 0)
        assert len(supports) == 1
        for k in pairs:
            sig = tuple(any(D[((1-i, i), S, v)][k] > 0 for v in ((0, 1), (1, 0)))
                        for i, S in product(I, bits))
            arrays[k].add(sig)
    assert all(len(a) == 4 for a in arrays.values())
    print(f"{cases} entries, {zeros} ties, {len(chosen)} selected sums, "
          f"{collisions} alternate decompositions, four arrays per edge")


if __name__ == "__main__":
    run()
